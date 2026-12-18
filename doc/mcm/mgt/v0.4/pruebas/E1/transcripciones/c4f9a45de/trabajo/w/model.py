import numpy as np
from scipy import stats
from grid import mean_wait
from low import Epos, Mix
def make(kU,p,a,kv1,kv2=None):
    if kv2 is None: kv2=kv1
    b=(1-p*a)/(1-p)
    U=stats.gamma(kU,scale=1/kU)
    V1=stats.gamma(kv1,scale=a/kv1); V2=stats.gamma(kv2,scale=b/kv2)
    Vcdf=lambda x: p*V1.cdf(x)+(1-p)*V2.cdf(x)
    Uq=(U.ppf(1e-15),U.ppf(1-1e-15)); Vq=(V1.ppf(1e-15),V2.ppf(1-1e-15))
    return U,V1,V2,Vcdf,Uq,Vq,b
def y(th,rho,h=0.01,tol=1e-11):
    U,V1,V2,Vcdf,Uq,Vq,b=make(*th)
    return mean_wait(U.cdf,Uq,Vcdf,Vq,rho,h,tol=tol)[0]
def ylow(th,rho):
    U,V1,V2,Vcdf,Uq,Vq,b=make(*th)
    p=th[1]
    return Epos(U.cdf, Mix([(p,V1),(1-p,V2)]), rho)
