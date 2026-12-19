import pandas as pd,numpy as np,sys,datetime as dt
from difflib import SequenceMatcher as SM
from scipy.optimize import linear_sum_assignment
sys.path.insert(0,'work')
A=pd.read_pickle('work/A.pkl');B=pd.read_pickle('work/B.pkl');R=pd.read_pickle('work/R.pkl')
def r(a,b): return SM(None,a,b).ratio()
def dl(a,b):
    n,m=len(a),len(b); d=[[0]*(m+1) for _ in range(n+1)]
    for i in range(n+1): d[i][0]=i
    for j in range(m+1): d[0][j]=j
    for i in range(1,n+1):
        for j in range(1,m+1):
            c=0 if a[i-1]==b[j-1] else 1
            d[i][j]=min(d[i-1][j]+1,d[i][j-1]+1,d[i-1][j-1]+c)
            if i>1 and j>1 and a[i-1]==b[j-2] and a[i-2]==b[j-1]: d[i][j]=min(d[i][j],d[i-2][j-2]+1)
    return d[n][m]
from collections import Counter
NV=Counter(t for s in list(A.nom)+list(B.nom) for t in s.split() if len(t)>1)
SV=Counter(t for s in list(A.pat)+list(A.mat)+list(B.pat)+list(B.mat) for t in s.split())
def typo(x,y,V):
    # x,y single tokens, not equal
    d=dl(x,y)
    rare = V[x]<3 or V[y]<3 or min(V[x],V[y])<0.04*max(V[x],V[y])
    if d==1 and rare: return True
    if d==2 and rare and min(len(x),len(y))>=5: return True
    return False
def pd_(s):
    try: return dt.date.fromisoformat(s)
    except: return None
def namesc(a,b):
    if not a or not b: return 0
    if a==b: return 3
    if a.replace(' ','')==b.replace(' ',''): return 2.5
    ta,tb=a.split(),b.split()
    if len(tb)==1 and len(tb[0])==1: return 1.5 if ta[0][0]==tb[0] else -3
    if len(ta)==1 and len(ta[0])==1: return 1.5 if tb[0][0]==ta[0] else -3
    if len(ta)!=len(tb) and (ta[0]==tb[0]): return 2
    if len(ta)==len(tb) and all(x==y or (len(y)==1 and x[0]==y) or (len(x)==1 and y[0]==x) for x,y in zip(ta,tb)): return 2
    if len(ta)==len(tb) and all(x==y or typo(x,y,NV) or (len(y)==1 and x[0]==y) or (len(x)==1 and y[0]==x) for x,y in zip(ta,tb)): return 1.8
    if typo(ta[0],tb[0],NV) : return 1.5
    if len(a.replace(' ',''))>=6 and typo(a.replace(' ',''),b.replace(' ',''),NV): return 1.5
    if set(ta)&set(tb): return 0.5
    return -3
def apsc(x,y,w,miss):
    if not x or not y: return miss
    if x==y: return w
    tx,ty=x.split(),y.split()
    if len(tx)==len(ty) and all(p==q or typo(p,q,SV) for p,q in zip(tx,ty)): return w*0.6
    if tx[0]==ty[0] : return w*0.6
    return -w
def datesc(a,b):
    if a==b: return 3
    da,db=pd_(a),pd_(b)
    diffc=sum(x!=y for x,y in zip(a,b))
    if da and db:
        d=abs((db-da).days)
        if d<=3 or 360<=d<=370: return 1.5
    ya,ma,dd=a.split('-');yb,mb,db_=b.split('-')
    if ya==yb and ma==db_ and dd==mb: return 1.5
    dy,dm,ddd=abs(int(ya)-int(yb)),abs(int(ma)-int(mb)),abs(int(dd)-int(db_))
    offs=[dy,dm,ddd]; small=(dy<=1 and dm<=1 and ddd<=3)
    if small and sum(x>0 for x in offs)==1: return 1.5
    if small and sum(x>0 for x in offs)==2: return 0.8
    if diffc==1: return 1.5
    if (ma,dd)==(mb,db_): return 0.5
    return -1.5
out=[]
for t in R.itertuples():
    a=A.iloc[t.i];b=B.iloc[t.j]
    toks=(b.pat+' '+b.mat).split()
    if len(toks)>=2:
        o=[(toks[0],' '.join(toks[1:])),(toks[-1],' '.join(toks[:-1]))]
        if b.lote=='L3': o=o[::-1]
        pens=[0,0.5 if b.lote=='L3' else 2.0]
    else: o=[(toks[0] if toks else '','')]; pens=[0]
    s_ap=max(apsc(a.pat,p,2.5,0)+apsc(a.mat,m,1.5,0)-pen for (p,m),pen in zip(o,pens))
    s=s_ap+namesc(a.nom,b.nom)+datesc(a.fecha,b.fecha)+(0.7 if a.mun==b.mun else -0.3)
    out.append(s)
R['s2']=out
R.to_pickle('work/R2.pkl')
M=np.full((len(A),len(B)),-50.0)
for t in R.itertuples(): M[t.i,t.j]=t.s2
ri,ci=linear_sum_assignment(-M)
P=pd.DataFrame({'i':ri,'j':ci,'s2':M[ri,ci]});P=P[P.s2>-50]
P.to_pickle('work/P2.pkl')
print(np.histogram(P.s2,bins=np.arange(-6,12,1)))
