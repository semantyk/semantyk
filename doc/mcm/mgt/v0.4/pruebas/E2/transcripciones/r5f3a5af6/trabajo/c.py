import pandas as pd, numpy as np, random
from collections import defaultdict
from scipy.optimize import minimize
def load(f):
    d=pd.read_csv(f); return set(frozenset(x) for x in zip(d.u,d.v))
v1=load('vista_1.csv'); v2=load('vista_2.csv'); c=pd.read_csv('candidatos.csv')
cs=[frozenset(x) for x in zip(c.u,c.v)]
B=v1&v2; O1=v1-v2; O2=v2-v1
typ={}
for e in B: typ[e]='B'
for e in O1: typ[e]='1'
for e in O2: typ[e]='2'
adj=defaultdict(dict)
for e,t in typ.items():
    u,v=tuple(e); adj[u][v]=t; adj[v][u]=t
def feat(p):
    u,v=sorted(p)
    au={w:t for w,t in adj[u].items() if w!=v}; av={w:t for w,t in adj[v].items() if w!=u}
    cnt=defaultdict(int)
    for w in set(au)&set(av):
        a,b=au[w],av[w]
        s=''.join(sorted([ '1' if x in 'B1' else '2' for x in (a,b)]))  # '11' both true-known, '12','22'
        cnt[s]+=1
    d1u=sum(t in 'B1' for t in au.values()); d1v=sum(t in 'B1' for t in av.values())
    d2u=sum(t=='2' for t in au.values()); d2v=sum(t=='2' for t in av.values())
    return [cnt['11'],cnt['12'],cnt['22'],d1u+d1v,d2u+d2v,min(d1u,d1v),abs(d2u-d2v)]
names=['c11','c12','c22','d1','d2','d1min','d2diff']
X={}
for e in typ: X[e]=feat(e)
for p in cs:
    if p not in X: X[p]=feat(p)
L=list(v1); U=list(O2); N=[p for p in cs if p not in v1 and p not in v2]
def arr(S): return np.array([X[e] for e in S],float)
XL,XU,XN=arr(L),arr(U),arr(N)
for nm,A in [('L',XL),('U',XU),('N',XN)]:
    print(nm,len(A),dict(zip(names,A.mean(0).round(3))))
pd.to_pickle((L,U,N,XL,XU,XN,names),'feats.pkl')
