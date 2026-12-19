import numpy as np, pandas as pd, sys
exec(open('d.py').read().split('for cols,nm')[0])
z=np.load('feat.npz'); P=z['P']
F2=np.load(sys.argv[4]); X=np.c_[feats(F,list(range(10))),F2,F2[:,:3]**2]
v1=pd.read_csv('vista_1.csv'); v2=pd.read_csv('vista_2.csv'); cdf=pd.read_csv('candidatos.csv')
nodes=sorted(set(v1.u)|set(v1.v)|set(v2.u)|set(v2.v)|set(cdf.u)|set(cdf.v))
def cvprob(Xa,ya):
    rng=np.random.default_rng(2); fo=rng.integers(0,5,len(ya)); g=np.zeros(len(ya))
    for k in range(5):
        pr,_=fit(Xa[fo!=k],ya[fo!=k]); g[fo==k]=pr(Xa[fo==k])
    return g
def calib(od,T):
    lo,hi=1e-4,1e4
    for _ in range(80):
        k=np.sqrt(lo*hi); s=np.clip(k*od,0,1).sum(); lo,hi=(k,hi) if s<T else (lo,k)
    return np.clip(k*od,0,1)
N2T=float(sys.argv[1]); NNT=float(sys.argv[2])
m2=in2; g=cvprob(X[m2],in1[m2].astype(float)); u=~in1[m2]; p2=calib(g[u]/(1-g[u]),N2T)
mn=inc&~in1&~in2; ya=np.r_[np.ones(in1.sum()),np.zeros(mn.sum())]
h=cvprob(np.r_[X[in1],X[mn]],ya); hn=h[ya==0]; pn=calib(hn/(1-hn),NNT)
prob=np.zeros(len(P)); prob[in1]=1; prob[np.where(m2)[0][u]]=p2; prob[np.where(mn)[0]]=pn
np.save('prob.npy',prob)
cand=np.where(inc)[0]; pc=prob[cand]; o=np.argsort(-pc); cs=np.cumsum(pc[o]); tot=pc.sum()
f1=2*cs/(np.arange(1,len(o)+1)+tot); kb=f1.argmax()+1
print('tot',tot,'k',kb,'expF1',f1.max(),'thr',pc[o][kb-1])
sel=cand[o[:kb]]
print('sel 2only',(in2&~in1)[sel].sum(),'none',mn[sel].sum())
pd.DataFrame({'u':[nodes[P[i,0]] for i in sel],'v':[nodes[P[i,1]] for i in sel]}).to_csv(sys.argv[3],index=False)
