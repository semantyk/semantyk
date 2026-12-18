import numpy as np, sys
sys.path.insert(0,'/tmp/e1/c95b66019/w')
from sim import wait_mean
from scipy import stats, integrate
def gen(rng,N,k,p,mu1,s1,s2):
    m1=np.exp(mu1+s1**2/2); m2=(1-(1-p)*m1)/p; mu2=np.log(m2)-s2**2/2
    U=rng.gamma(k,1/k,N)
    B=rng.random(N)<p
    V=np.where(B, np.exp(mu2+s2*rng.standard_normal(N)), np.exp(mu1+s1*rng.standard_normal(N)))
    return U,V
def low(r,k,p,mu1,s1,s2):
    m1=np.exp(mu1+s1**2/2); m2=(1-(1-p)*m1)/p; mu2=np.log(m2)-s2**2/2
    Vh=stats.lognorm(s2,0,np.exp(mu2)); Ul=stats.gamma(k,0,1/k)
    g=lambda x: Ul.pdf(x)*integrate.quad(lambda w: Vh.pdf(w)*(w-x/r), x/r, 5)[0]
    return p*integrate.quad(g,0,r*5,limit=200)[0]
