import pandas as pd, numpy as np
from scipy.optimize import minimize
exec(open('g.py').read().split('# cross-fit')[0])
mask=(XL[:,0]+XL[:,1]+XL[:,2])>=2
print('frac L cn>=2',mask.mean())
P=AL[mask]; Q=AN
rng=np.random.default_rng(2); K=5
fp=rng.integers(0,K,len(P)); fq=rng.integers(0,K,len(Q))
sP=np.zeros(len(P)); sQ=np.zeros(len(Q))
for k in range(K):
    b=fit(P[fp!=k],Q[fq!=k]); sP[fp==k]=score(b,P[fp==k]); sQ[fq==k]=score(b,Q[fq==k])
print('coef',np.round(fit(P,Q),2))
qs=np.quantile(np.r_[sP,sQ],np.linspace(0,1,11))
for i in range(10):
    a,b2=qs[i],qs[i+1]; nl=((sP>=a)&(sP<b2)).mean(); nu=((sQ>=a)&(sQ<b2)).mean()
    print(f'{a:6.2f} {b2:6.2f} L {nl:.3f} N {nu:.3f} ratio N/L {nu/max(nl,1e-9):.3f}')
pd.to_pickle((sP,sQ),'scoresN.pkl')
