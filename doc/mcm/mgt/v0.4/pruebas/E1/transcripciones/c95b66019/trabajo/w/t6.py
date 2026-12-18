import numpy as np, sys
sys.path.insert(0,'.')
from sim import wait_mean
from scipy import stats, integrate, optimize
p=0.1805; m1=0.7639; m2=(1-(1-p)*m1)/p; s1=0.0588*m1; s2=0.0604*m2
def lowN(r,k):
    Vh=stats.norm(m2,s2); Ul=stats.gamma(k,0,1/k)
    g=lambda x: Ul.pdf(x)*integrate.quad(lambda w: Vh.pdf(w)*(w-x/r), x/r, 5)[0]
    return p*integrate.quad(g,0,r*5,limit=200)[0]
k=optimize.brentq(lambda k: np.log(lowN(0.15,k)/2.3172e-7),15,30); print('k',k)
rhos=[0.3,0.35,0.4,0.5,0.6,0.7,0.8,0.9,0.95]
res=[]
for seed in range(3):
    rng=np.random.default_rng(seed+10); N=10_000_000
    U=rng.gamma(k,1/k,N); B=rng.random(N)<p
    V=np.where(B, rng.normal(m2,s2,N), rng.normal(m1,s1,N))
    res.append([wait_mean(r,U,V) for r in rhos])
print(dict(zip(rhos,np.round(np.mean(res,0),5))))
