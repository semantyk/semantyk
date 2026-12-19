import pandas as pd, difflib, math, sys
from collections import defaultdict
import numpy as np
from scipy.optimize import linear_sum_assignment
A=pd.read_csv('/tmp/e2/r2df56a29/registro_A.csv',dtype=str).fillna('')
B=pd.read_csv('/tmp/e2/r2df56a29/registro_B.csv',dtype=str).fillna('')
from functools import lru_cache
@lru_cache(maxsize=None)
def sim(x,y):
    x=x.lower();y=y.lower()
    if x==y: return 1.0
    return difflib.SequenceMatcher(None,x,y).ratio()
munis=sorted(set(A.municipio))
def normmun(m):
    s=m.lower().replace(' ','').replace('.','')
    best=max(munis,key=lambda c: sim(s,c.lower().replace(' ','')) + (0.3 if abbr(c).lower()==s[:len(abbr(c))] and False else 0))
    return best
def expand(m):
    s=m.strip()
    t=s.lower()
    rep={'v. de ':'valle de ','v.de ':'valle de ','r. de ':'real de ','pto. ':'puerto ','pto .':'puerto ','s. ':'san ','v. ':'villa ','v.':'villa '}
    for k,v in rep.items():
        if t.startswith(k): t=v+t[len(k):];break
    return t
def abbr(c): return c
mcache={}
def mun(m):
    if m in mcache: return mcache[m]
    t=expand(m)
    best=max(munis,key=lambda c: sim(t,c.lower()))
    mcache[m]=best; return best
B['mun']=B.municipio.map(mun)
def bdate(r):
    d=r.nacimiento.split('/')
    if r.lote in('L2','L3'): return (int(d[2]),int(d[0]),int(d[1]))
    return (int(d[2]),int(d[1]),int(d[0]))
B['f']=B.apply(bdate,axis=1)
A['f']=A.fecha_nac.map(lambda s: tuple(int(x) for x in s.split('-')))
def bap(r):
    ap=r.apellidos.split()
    if r.lote=='L3' and len(ap)==2: ap=[ap[1],ap[0]]
    if len(ap)==1: return ap[0],''
    return ap[0],' '.join(ap[1:])
B[['pat','mat']]=B.apply(lambda r: pd.Series(bap(r)),axis=1)
def close(x,y,w):
    if x==y: return 0
    sa,sb=f"{x:0{w}d}",f"{y:0{w}d}"
    nd=sum(p!=q for p,q in zip(sa,sb))
    if abs(x-y)==1 or nd==1 or sorted(sa)==sorted(sb): return 1
    if abs(x-y)<=2: return 1.5
    return 9
import datetime
def dd(a):
    try: return datetime.date(*a).toordinal()
    except Exception: return None
def datescore(a,b):
    v=datescore0(a,b)
    x,y=dd(a),dd(b)
    if x and y:
        k=abs(x-y)
        if 0<k<=3: v=max(v,2.5)
        elif 0<k<=35: v=max(v,0.0)
    return v
def datescore0(a,b):
    if a==b: return 4.0
    ya,ma,da=a;yb,mb,db=b
    if ya==yb and ma==db and da==mb: return 2.0
    wrong=[(x,y) for x,y in ((ya,yb),(ma,mb),(da,db)) if x!=y]
    if len(wrong)>=2:
        if all(abs(x-y)<=1 for x,y in wrong): return 0.0
        return -4.0
    if ya!=yb:
        if abs(ya-yb)==1: return 2.0
        sa,sb=str(ya),str(yb)
        if sorted(sa)==sorted(sb) or sum(p!=q for p,q in zip(sa,sb))==1: return 0.5
        return -2.5
    if ma!=mb:
        return 1.5 if abs(ma-mb)<=1 else 1.0
    if abs(da-db)<=2: return 2.5
    sa,sb=f"{da:02d}",f"{db:02d}"
    if sa[::-1]==sb or sum(p!=q for p,q in zip(sa,sb))==1: return 2.0
    return 1.0
def namescore(an,bn):
    at=an.split(); bt=bn.split()
    vals=[]
    for t in bt:
        if t.endswith('.') and len(t)<=2:
            ok=any(x[0].lower()==t[0].lower() for x in at)
            vals.append(0.5 if ok else -6)
        else:
            m=max(sim(t,x) for x in at)
            m=max(m,sim(t,an.replace(' ','')[:len(t)]),sim(t,an.replace(' ','')[-len(t):]))
            vals.append(3 if m>=0.99 else 2 if m>=0.8 else 0.5 if m>=0.7 else -6)
    if not vals: return 0
    best=max(vals)
    if best>=2:
        # extra unmatched tokens: mild penalty
        return best - 0.5*sum(1 for v in vals if v<0)
    return sum(vals)/len(vals)
def apscore(x,y):
    if not y: return 0
    m=sim(x,y)
    return 2.5 if m>=0.99 else 1.5 if m>=0.8 else -0.5 if m>=0.65 else -3
rows=[]
from collections import Counter
import math
NC=Counter(t.lower() for n in A.nombre for t in n.split())
SC=Counter(list(A.ap_paterno.str.lower())+list(A.ap_materno.str.lower()))
NA=len(A)
def fw(a,b):
    # frequency bonus for exactly agreeing fields
    w=0
    bt=[t.lower() for t in b['nombre'].split() if not t.endswith('.')]
    at=[t.lower() for t in a['nombre'].split()]
    for t in bt:
        if t in at: w+=math.log(NA/NC[t])/2-1.5
    for x,y in ((a['ap_paterno'],b['pat']),(a['ap_materno'],b['mat'])):
        if y and x.lower()==y.lower(): w+=math.log(2*NA/SC[x.lower()])/2-1.5
    return w
Ar=A.to_dict('records'); Br=B.to_dict('records')
for i,a in enumerate(Ar):
    for j,b in enumerate(Br):
        # blocking
        if a['f']!=b['f'] and sim(a['ap_paterno'],b['pat'])<0.7 and sim(a['ap_materno'],b['pat'])<0.7: continue
        ds=datescore(a['f'],b['f'])
        if ds<-3 and not (sim(a['ap_paterno'],b['pat'])>0.8 and sim(a['nombre'].split()[0],b['nombre'].split()[0])>0.8): continue
        sp=apscore(a['ap_paterno'],b['pat'])
        sm=apscore(a['ap_materno'],b['mat'])
        if not b['mat']: sm=0
        sn=namescore(a['nombre'],b['nombre'])
        mu=1.0 if a['municipio']==b['mun'] else -0.5
        tot=ds+sp+sm+sn+mu+fw(a,b)
        rows.append((i,j,tot,ds,sp,sm,sn,mu,fw(a,b)))
df=pd.DataFrame(rows,columns='i j tot ds sp sm sn mu fw'.split())
df.to_pickle('/tmp/e2/r2df56a29/w/pairs7.pkl')
print(len(df)); print(df.tot.describe())
