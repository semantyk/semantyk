import pandas as pd, numpy as np, difflib, unicodedata, sys
from scipy.optimize import linear_sum_assignment
a=pd.read_csv('registro_A.csv',dtype=str).fillna('')
b=pd.read_csv('registro_B.csv',dtype=str).fillna('')
def n(s): 
    s=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower().strip()
    return s
canon=sorted(set(a.municipio))
cl={c:n(c).split()[-1] for c in canon}
def mun(s):
    s=n(s).replace('.',' ')
    t=s.replace(' ','')
    best=max(canon,key=lambda c:(difflib.SequenceMatcher(None,cl[c],t[-len(cl[c]):]).ratio(), difflib.SequenceMatcher(None,n(c).replace(' ',''),t).ratio()))
    return best
a['m']=a.municipio
mm={s:mun(s) for s in set(b.municipio)}
b['m']=b.municipio.map(mm)
a['y'],a['mo'],a['d']=zip(*[tuple(map(int,x.split('-'))) for x in a.fecha_nac])
MD={'L2','L3'}
def pb(r):
    p=list(map(int,r.nacimiento.split('/')))
    if r.lote in MD: return p[2],p[0],p[1]
    return p[2],p[1],p[0]
b['y'],b['mo'],b['d']=zip(*[pb(r) for _,r in b.iterrows()])
def sim(x,y):
    if not x or not y: return None
    return difflib.SequenceMatcher(None,x,y).ratio()
def namesim(na,nb):
    A=n(na).split(); B=n(nb).replace('.','').split()
    if not A or not B: return 0.5
    best=0
    for tb in B:
        for ta in A:
            if len(tb)==1: s=0.85 if ta[0]==tb else 0
            else: s=sim(ta,tb)
            best=max(best,s)
    # first token bonus
    if len(B[0])>1 and sim(A[0],B[0])>0.8: best=max(best,sim(A[0],B[0]))
    return best
def datescore(ra,rb):
    ya,ma,da=ra; yb,mb,db=rb
    if (ya,ma,da)==(yb,mb,db): return 4
    if ya==yb and ma==db and da==mb: return 2.5
    k=(ya==yb)+(ma==mb)+(da==db)
    if k==2:
        if ya!=yb and abs(ya-yb)<=10: return 2.5
        return 2.5
    if ya==yb and abs((ma*31+da)-(mb*31+db))<=3: return 1.5
    if k==1: return -2
    return -4
A=a.to_dict('records'); B=b.to_dict('records')
for r in A:
    r['pa']=n(r['ap_paterno']); r['ma']=n(r['ap_materno'])
for r in B:
    t=n(r['apellidos']).split(); r['p1']=t[0] if t else ''; r['p2']=t[1] if len(t)>1 else ''
S=np.full((len(A),len(B)),-50.0)
det={}
for i,ra in enumerate(A):
    da=(ra['y'],ra['mo'],ra['d'])
    for j,rb in enumerate(B):
        ds=datescore(da,(rb['y'],rb['mo'],rb['d']))
        sp=sim(ra['pa'],rb['p1']) or 0
        if ds<0 and sp<0.75: continue
        # surname
        sm=sim(ra['ma'],rb['p2'])
        sc_sur = (sp-0.6)*15
        if sm is None: sc_sur+=0
        else: sc_sur+=(sm-0.6)*10
        # swapped order option
        if ra['ma'] and rb['p2']:
            alt=(sim(ra['ma'],rb['p1'])-0.6)*15+(sim(ra['pa'],rb['p2'])-0.6)*10-1
            sc_sur=max(sc_sur,alt)
        ns=namesim(ra['nombre'],rb['nombre'])
        sc=sc_sur+(ns-0.6)*12+ds*1.5+(1.0 if ra['m']==rb['m'] else -0.5)
        S[i,j]=sc
r,c=linear_sum_assignment(-S)
th=float(sys.argv[1]) if len(sys.argv)>1 else 5
out=[(A[i]['id_a'],B[j]['id_b'],S[i,j]) for i,j in zip(r,c) if S[i,j]>th]
pd.DataFrame(out,columns=['id_a','id_b','s']).to_csv('s/scored.csv',index=False)
pd.DataFrame([o[:2] for o in out],columns=['id_a','id_b']).to_csv('s/resp.csv',index=False)
allp=[S[i,j] for i,j in zip(r,c)]
print(len(out)); print(np.histogram(allp,bins=[-60,-10,-5,0,2,4,6,8,10,12,15,20,40]))
print(mm)
