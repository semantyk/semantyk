import sys,time; sys.path.insert(0,'s')
import numpy as np
from scipy import stats
rng=np.random.default_rng(int(sys.argv[1]))
k=21.2; a,b=0.764,2.074; p=(b-1)/(b-a); s=np.sqrt(np.log(1+0.06**2))
def sim(rho,n=10**7,burn=10**5):
    N=n+burn
    U=rng.gamma(k,1/k,N)
    m=np.where(rng.random(N)<p,a,b)
    V=m*np.exp(s*rng.standard_normal(N)-s*s/2)
    # W_n = max(0, W_{n-1} + V_{n-1} - U_n/rho)
    X=np.empty(N); X[0]=0; X[1:]=V[:-1]-U[1:]/rho
    S=np.cumsum(X)
    Wt=S-np.minimum(np.minimum.accumulate(S),0)
    return Wt[burn:].mean()
for rho in [0.9,0.95,0.5,0.3]:
    print(rho,[round(sim(rho),5) for _ in range(3)],flush=True)
