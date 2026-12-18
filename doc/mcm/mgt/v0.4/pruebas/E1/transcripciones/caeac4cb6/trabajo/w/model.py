import numpy as np,sys
sys.path.insert(0,'/tmp/e1/caeac4cb6/w')
from sim import meanwait
def gen(N,k,p,b,cv,seed,vkind='ln',ukind='g'):
    rng=np.random.default_rng(seed)
    if ukind=='g': U=rng.gamma(k,1/k,N)
    a=(1-p*b)/(1-p)
    hi=rng.random(N)<p
    m=np.where(hi,b,a)
    if vkind=='ln':
        s=np.sqrt(np.log(1+cv**2)); V=m*np.exp(rng.normal(-s*s/2,s,N))
    elif vkind=='n': V=m*(1+cv*rng.normal(size=N))
    elif vkind=='g': kk=1/cv**2; V=m*rng.gamma(kk,1/kk,N)
    return U,V
def curve(rhos,k,p,b,cv,N=10_000_000,seed=0,**kw):
    U,V=gen(N,k,p,b,cv,seed,**kw)
    return [meanwait(U/r,V)[0] for r in rhos]
