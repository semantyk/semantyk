import numpy as np,sys
sys.path.insert(0,'/tmp/e1/caeac4cb6/w')
from sim import meanwait
def gen(N,k,p,b,c1,c2,seed):
    rng=np.random.default_rng(seed)
    U=rng.gamma(k,1/k,N)
    a=(1-p*b)/(1-p)
    hi=rng.random(N)<p
    m=np.where(hi,b,a); s=np.where(hi,np.sqrt(np.log(1+c2**2)),np.sqrt(np.log(1+c1**2)))
    V=m*np.exp(rng.normal(size=N)*s - s*s/2)
    return U,V
def curve(rhos,k,p,b,c1,c2,N=10_000_000,seed=0):
    U,V=gen(N,k,p,b,c1,c2,seed)
    return np.array([meanwait(U/r,V)[0] for r in rhos])
