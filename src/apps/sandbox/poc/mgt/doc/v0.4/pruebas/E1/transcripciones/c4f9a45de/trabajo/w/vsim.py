import numpy as np
from sim import lindley_mean
rng=np.random.default_rng(11)
kU,p,a,k1,k2=20.627753,0.81983205,0.76338807,288.2018,271.4753
b=(1-p*a)/(1-p)
N=20_000_000
for rho in [0.3,0.5,0.7]:
    U=rng.gamma(kU,1/kU,N); hi=rng.random(N)>p
    V=np.where(hi,rng.gamma(k2,b/k2,N),rng.gamma(k1,a/k1,N))
    print(rho,lindley_mean(V-U/rho)[0],flush=True)
