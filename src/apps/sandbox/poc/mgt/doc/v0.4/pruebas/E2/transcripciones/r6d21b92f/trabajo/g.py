import numpy as np, pandas as pd
from scipy.optimize import minimize
exec(open('d.py').read().split('for cols,nm')[0])
z=np.load('feat.npz'); P=z['P']
v1=pd.read_csv('vista_1.csv'); v2=pd.read_csv('vista_2.csv'); cdf=pd.read_csv('candidatos.csv')
nodes=sorted(set(v1.u)|set(v1.v)|set(v2.u)|set(v2.v)|set(cdf.u)|set(cdf.v))
cols=list(range(10)); X=feats(F,cols)
def cvprob(Xa,ya,Xb):
    rng=np.random.default_rng(2); fo=rng.integers(0,5,len(ya)); g=np.zeros(len(ya)); gb=np.zeros(len(Xb))
    for k in range(5):
        pr,_=fit(Xa[fo!=k],ya[fo!=k]); g[fo==k]=pr(Xa[fo==k]); gb+=pr(Xb)/5
    return g,gb
import sys
N2T=float(sys.argv[1]); NNT=float(sys.argv[2])
m2=in2; g,_=cvprob(X[m2],in1[m2].astype(float),X[:1]); u=~in1[m2]
od=g[u]/(1-g[u])
lo,hi=1e-3,1e3
for _ in range(60):
    k=np.sqrt(lo*hi); s=np.clip(k*od,0,1).sum()
    lo,hi=(k,hi) if s<N2T else (lo,k)
p2=np.clip(k*od,0,1)
mn=inc&~in1&~in2; Xa=np.r_[X[in1],X[mn]]; ya=np.r_[np.ones(in1.sum()),np.zeros(mn.sum())]
h,_=cvprob(Xa,ya,X[:1]); hn=h[ya==0]; odn=hn/(1-hn)
lo,hi=1e-3,1e3
for _ in range(60):
    k=np.sqrt(lo*hi); s=np.clip(k*odn,0,1).sum()
    lo,hi=(k,hi) if s<NNT else (lo,k)
pn=np.clip(k*odn,0,1)
prob=np.zeros(len(P)); prob[in1&~in2]=1; prob[np.where(m2)[0][u]]=p2; prob[np.where(mn)[0]]=pn
cand=np.where(inc)[0]; pc=prob[cand]; o=np.argsort(-pc); cs=np.cumsum(pc[o]); tot=pc.sum()
f1=2*cs/(np.arange(1,len(o)+1)+tot); kbest=f1.argmax()+1
print('tot exp',tot,'k',kbest,'expF1',f1.max(),'thr',pc[o][kbest-1])
sel=cand[o[:kbest]]
print('sel 1only',(in1&~in2)[sel].sum(),'2only',(in2&~in1)[sel].sum(),'none',mn[sel].sum())
pd.DataFrame({'u':[nodes[P[i,0]] for i in sel],'v':[nodes[P[i,1]] for i in sel]}).to_csv(sys.argv[3],index=False)
