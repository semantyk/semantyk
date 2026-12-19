import numpy as np,time
from scipy import stats
from grid import *
k=21.26; U=stats.gamma(k,scale=1/k)
p,a,b,kv=0.8,0.75,2.0,278
V1=stats.gamma(kv,scale=a/kv); V2=stats.gamma(kv,scale=b/kv)
Vcdf=lambda x: p*V1.cdf(x)+(1-p)*V2.cdf(x)
Uq=(U.ppf(1e-14),U.ppf(1-1e-14)); Vq=(V1.ppf(1e-14),V2.ppf(1-1e-14))
for rho in [0.5,0.9]:
  for h in [0.004,0.002,0.001]:
    t=time.time(); print(rho,h,mean_wait(U.cdf,Uq,Vcdf,Vq,rho,h,tol=1e-10),time.time()-t,flush=True)
