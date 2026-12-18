import pandas as pd, numpy as np, unicodedata, re, sys
from difflib import SequenceMatcher
from scipy.optimize import linear_sum_assignment
D='/tmp/e2/r20938f1f/'
A=pd.read_csv(D+'registro_A.csv',dtype=str).fillna('')
B=pd.read_csv(D+'registro_B.csv',dtype=str).fillna('')
def n(s):
    s=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()
    return re.sub(r'[^a-z. ]','',s).strip()
def sim(a,b):
    if not a or not b: return 0.0
    return SequenceMatcher(None,a,b).ratio()
munis=sorted(set(A.municipio))
def nm(m):
    m=n(m).replace(' ','')
    best=max(munis,key=lambda x: sim(m,n(x).replace(' ','')))
    # abbreviations like v. tlaren
    return best
def nm2(m):
    s=n(m)
    cands=[]
    for x in munis:
        xn=n(x)
        sc=sim(s.replace(' ',''),xn.replace(' ',''))
        if '.' in s:
            pre,_,rest=s.partition('.')
            rest=rest.strip()
            xw=xn.split()
            if xw and xw[0].startswith(pre.strip()) and rest:
                sc=max(sc,sim(rest.replace(' ',''),''.join(xw[1:]).replace('de','',1) if False else ' '.join(xw[1:]).replace('de ','').replace(' ',''))+0.05)
        cands.append((sc,x))
    return max(cands)[1]
B['mun']=B.municipio.map(nm2)
A['mun']=A.municipio
DMY={'L1','L4','L5'}
def pdate(r):
    p=r.nacimiento.split('/')
    if r.lote in DMY: d,m,y=p
    else: m,d,y=p
    return (int(y),int(m),int(d))
B['f']=B.apply(pdate,axis=1)
A['f']=A.fecha_nac.map(lambda s: tuple(int(x) for x in s.split('-')))
import datetime as dt
def dd(t):
    try: return dt.date(*t)
    except: return None
def dsc(a,b):
    if a==b: return 1.0
    da_,db_=dd(a),dd(b)
    if da_ and db_:
        k=abs((da_-db_).days)
        if k<=3 or k in (28,29,30,31) or 362<=k<=368: return 0.8
    ya,ma,da=a; yb,mb,db=b
    same=sum([ya==yb,ma==mb,da==db])
    if ya==yb and ma==db and da==mb: return 0.7
    if same==2:
        if ya!=yb:
            return 0.75 if abs(ya-yb)<=1 or sum(c1!=c2 for c1,c2 in zip(str(ya),str(yb)))==1 else 0.5
        return 0.75
    return 0.0
A['nom']=A.nombre.map(n); A['p']=A.ap_paterno.map(n); A['mt']=A.ap_materno.map(n)
B['nom']=B.nombre.map(n); B['ap']=B.apellidos.map(n)
def nsc(a,b):
    if b.endswith('.') and len(b)<=3:
        return 0.8 if a.startswith(b[0]) else 0.0
    aw=a.split(); bw=b.split()
    s=sim(a,b)
    # compuesto incompleto
    if len(aw)!=len(bw):
        s=max(s, max(sim(x,y) for x in aw for y in bw)*0.92)
    # initials
    s=max(s, 0.8 if all(len(y.rstrip('.'))==1 for y in bw[1:]) and sim(aw[0],bw[0])>0.85 and len(aw)>1 and len(bw)>1 and aw[1][0]==bw[1][0] else 0)
    return s
def asc(p,mt,ap,swap):
    w=ap.split()
    if swap: o=[mt,p]
    else: o=[p,mt]
    if len(w)==1:
        return sim(p,w[0])*0.95
    return 0.5*sim(o[0],w[0])+0.5*sim(o[1],' '.join(w[1:]))
SWAP=set(sys.argv[1].split(',')) if len(sys.argv)>1 and sys.argv[1] else set()
rows=[]
Ar=A.to_dict('records'); Br=B.to_dict('records')
S=np.zeros((len(Ar),len(Br)))
det={}
for i,a in enumerate(Ar):
    for j,b in enumerate(Br):
        ds=dsc(a['f'],b['f'])
        if ds==0: 
            # allow if names very strong
            pass
        ns=nsc(a['nom'],b['nom'])
        if ns<0.6: continue
        sw=b['lote'] in SWAP
        aps=asc(a['p'],a['mt'],b['ap'],sw)
        if aps<0.6: continue
        ms=1.0 if a['mun']==b['mun'] else 0.0
        sc=2.5*ds+1.5*ns+2.0*aps+0.6*ms
        S[i,j]=sc
        det[(i,j)]=(ds,ns,aps,ms)
np.save(D+'s/S.npy',S)
import pickle; pickle.dump(det,open(D+'s/det.pkl','wb'))
th=float(sys.argv[2]) if len(sys.argv)>2 else 5.0
r,c=linear_sum_assignment(-np.maximum(S-th+0.5,0))
out=[(Ar[i]['id_a'],Br[j]['id_b'],S[i,j],Br[j]['lote'])+det.get((i,j),(0,0,0,0)) for i,j in zip(r,c) if S[i,j]>0]
df=pd.DataFrame(out,columns=['id_a','id_b','s','lote','ds','ns','aps','ms'])
df.to_csv(D+'s/all.csv',index=False)
print(len(df),(df.s>=th).sum())
print(df.groupby('lote').agg(n=('s','size'),s=('s','mean'),ds=('ds','mean'),aps=('aps','mean'),ms=('ms','mean')))
print(np.histogram(df.s,bins=[0,3,4,4.5,5,5.5,6,6.5,7,8])[0])
sel=df[df.s>=th]
ua=set(range(len(Ar)))-{i for i,j in zip(r,c) if S[i,j]>=th}
ub=set(range(len(Br)))-{j for i,j in zip(r,c) if S[i,j]>=th}
from collections import defaultdict
idx=defaultdict(list)
for i in ua: idx[Ar[i]['f']].append(i)
cnt=0
for j in ub:
    for i in idx.get(Br[j]['f'],[]):
        a=Ar[i];b=Br[j]
        cnt+=1
        if cnt<40: print(a['id_a'],a['nombre'],a['ap_paterno'],a['ap_materno'],a['fecha_nac'],a['mun'],'|',b['id_b'],b['lote'],b['nombre'],b['apellidos'],b['nacimiento'],b['municipio'],round(S[i,j],2))
print(cnt)
