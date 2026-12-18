import numpy as np
from mc import *
k=20.5;p=0.18;r=2.714;s=0.059
a=1/(np.exp(s*s/2)*((1-p)+p*r))
su=lambda rng,N: rng.gamma(k,1/k,N)
def sv(rng,N):
    hi=rng.random(N)<p; return np.where(hi,a*r,a)*np.exp(s*rng.normal(size=N))
for rho in (0.9,0.95):
    vals=[ymc(rho,su,sv,N=10_000_000,reps=1,seed=i)[0] for i in range(8)]
    print(rho,np.mean(vals),np.std(vals)/np.mean(vals))
