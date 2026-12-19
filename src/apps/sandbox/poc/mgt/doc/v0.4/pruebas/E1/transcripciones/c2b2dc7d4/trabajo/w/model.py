import numpy as np
from scipy import stats
def ln(mean,cv):
    s=np.sqrt(np.log(1+cv**2)); return stats.lognorm(s,scale=mean/np.sqrt(1+cv**2))
def gm(mean,cv):
    k=1/cv**2; return stats.gamma(k,scale=mean/k)
def make(k=21.2,p=0.18,mlo=0.764,mhi=2.074,c1=0.059,c2=0.0604,ufam='gamma',vfam='ln'):
    if ufam=='gamma': U=gm(1,1/np.sqrt(k))
    elif ufam=='norm': U=stats.norm(1,1/np.sqrt(k))
    elif ufam=='ln': U=ln(1,1/np.sqrt(k))
    F=ln if vfam=='ln' else gm
    L=F(mlo,c1); H=F(mhi,c2)
    Vcdf=lambda x:(1-p)*L.cdf(x)+p*H.cdf(x)
    Vr=(0, mhi*(1+12*c2)); Ur=(max(0,U.ppf(1e-15)),U.ppf(1-1e-15))
    return Vcdf,Vr,U.cdf,Ur
