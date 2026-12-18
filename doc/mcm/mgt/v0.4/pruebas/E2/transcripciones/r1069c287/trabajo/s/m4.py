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
def near(x,y,t): return abs(x-y)<=t
def datescore(ra,rb):
    ya,ma,da=ra; yb,mb,db=rb
    eq=[ya==yb,ma==mb,da==db]; k=sum(eq)
    if k==3: return 4
    if ya==yb and ma==db and da==mb: return 3
    try:
        import datetime as _d
        if abs((_d.date(ya,ma,da)-_d.date(yb,mb,db)).days)<=3: return 3
    except Exception: pass
    if k==2:
        if not eq[0]: return 3 if (abs(ya-yb)<=1 or abs(ya-yb)%9==0 or abs(ya-yb)==10) else 1.5
        if not eq[1]: return 3 if abs(ma-mb)<=1 else 2
        return 3 if abs(da-db)<=1 or abs(da-db)%9==0 or abs(da-db)==10 else 2
    if k==1:
        # one exact, others near
        nr=[abs(ya-yb)<=1, abs(ma-mb)<=1, abs(da-db)<=2]
        if all(e or n for e,n in zip(eq,nr)): return 1.5
        return -2.5
    return -4
def datescore_old(ra,rb):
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
from collections import Counter
cnt=Counter([r['pa'] for r in A]+[r['ma'] for r in A if r['ma']])
tot=sum(cnt.values())
RW={k:min(3,0.6*np.log(tot/v/20)) if tot/v>20 else 0 for k,v in cnt.items()}
NC=Counter(n(r['nombre']).split()[0] for r in A)
S=np.full((len(A),len(B)),-50.0)
def surs(pa,ma,P1,P2):
    s1=sim(pa,P1) or 0
    if s1==1: v=4+RW.get(pa,0)
    elif s1>=0.8: v=2.5
    elif s1>=0.65: v=0
    else: v=-6
    if not ma or not P2: return v
    s2=sim(ma,P2)
    if s2==1: v+=3+RW.get(ma,0)
    elif s2>=0.8: v+=2
    elif s2>=0.65: v+=0
    else: v+=-4
    return v
def nsc(na,nbb):
    Aa=n(na).split(); Bb=n(nbb).replace('.',' ').split()
    if not Aa or not Bb: return 0
    best=-12
    for tb in Bb:
        for ta in Aa:
            if len(tb)==1:
                s=0.5 if ta[0]==tb else -12
            else:
                q=sim(ta,tb)
                if q==1: s=4+(0.5*np.log(len(A)/NC[ta]/15) if NC.get(ta) and len(A)/NC[ta]>15 else 0)
                elif q>=0.8: s=2.5
                elif q>=0.7: s=0
                else: s=-12
            best=max(best,s)
    return best
DM={4:7,3:4,2.5:3,2:2,1.5:0,-2.5:-5,-4:-8}
for i_,ra in enumerate(A):
    da=(ra['y'],ra['mo'],ra['d'])
    for j_,rb in enumerate(B):
        ds=DM[datescore(da,(rb['y'],rb['mo'],rb['d']))]
        if rb['p2']:
            st=surs(ra['pa'],ra['ma'],rb['p1'],rb['p2']); sw=surs(ra['pa'],ra['ma'],rb['p2'],rb['p1'])
            if rb['lote']=='L3': su=max(sw,st-4)
            else: su=max(st,sw-4)
        else:
            su=max(surs(ra['pa'],'',rb['p1'],''), surs(ra['ma'],'',rb['p1'],'')-3 if ra['ma'] else -99)
        if su+ds<-6: continue
        S[i_,j_]=su+ds+nsc(ra['nombre'],rb['nombre'])+(1.5 if ra['m']==rb['m'] else -0.5)
r,c=linear_sum_assignment(-S)
th=float(sys.argv[1]) if len(sys.argv)>1 else 5
out=[(A[i]['id_a'],B[j]['id_b'],S[i,j]) for i,j in zip(r,c) if S[i,j]>th]
pd.DataFrame(out,columns=['id_a','id_b','s']).to_csv('s/scored.csv',index=False)
pd.DataFrame([o[:2] for o in out],columns=['id_a','id_b']).to_csv('s/resp.csv',index=False)
allp=[S[i,j] for i,j in zip(r,c)]
print(len(out)); print(np.histogram(allp,bins=[-60,-10,-5,0,2,4,6,8,10,12,15,20,40]))
print(mm)
