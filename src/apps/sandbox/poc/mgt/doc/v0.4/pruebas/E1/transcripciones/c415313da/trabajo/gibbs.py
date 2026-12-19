import numpy as np, pandas as pd, scipy.stats as st, json, sys
exec(open('model.py').read().split('def kf_ll')[0])
p=np.load('params.npy'); phi=np.tanh(p[0]); tau=np.exp(p[1]); sA=np.exp(p[2]); sB=np.exp(p[3]); lf=np.array([p[4],p[5]])[yr]
if len(sys.argv)>1: sB=float(sys.argv[1]) if sys.argv[1]!="x" else sB; 
rng=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 1)
# AR1 precision (unit mean deviations)
Q=np.zeros((T,T))
for t in range(T):
    Q[t,t]= (1 if t in (0,T-1) else 1+phi**2)
    if t<T-1: Q[t,t+1]=Q[t+1,t]=-phi
Q/=tau**2
mu=p[6:].copy()
x=np.where(np.isnan(yA), np.nan, yA); 
x=np.array([np.full(T,mu[i]) for i in range(S)])
NIT=6000; burn=1000
samp=[]
oneQ=Q.sum(1)
for it in range(NIT):
    # impute censored
    zA=yA.copy(); zB=yB-lf
    def tn(xm,ub,sd,mask):
        cdf=st.norm.cdf((ub-xm)/sd); u=rng.uniform(size=xm.shape)*cdf
        u=np.clip(u,1e-300,None); return xm+sd*st.norm.ppf(u)
    if cA.any(): zA[cA]=tn(x[cA],LDA,sA,None)
    if cB.any():
        ub=(LDB-lf)[None,:].repeat(S,0); zB[cB]=tn(x[cB],ub[cB],sB,None)
    for i in range(S):
        prec=Q.copy(); h=Q@np.full(T,mu[i])
        oa=~np.isnan(zA[i]); ob=~np.isnan(zB[i])
        prec[np.diag_indices(T)]+=oa/sA**2+ob/sB**2
        h+=np.where(oa,zA[i],0)/sA**2+np.where(ob,zB[i],0)/sB**2
        L=np.linalg.cholesky(prec); m=np.linalg.solve(prec,h)
        x[i]=m+np.linalg.solve(L.T,rng.standard_normal(T))
        # mu | x  flat prior
        s1=oneQ.sum(); mu[i]=rng.normal(oneQ@x[i]/s1, 1/np.sqrt(s1))
    if it>=burn and it%2==0: samp.append(x.copy())
samp=np.array(samp)
np.save('samp.npy',samp)
