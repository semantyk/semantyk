import numpy as np
from scipy import stats
from solver2 import wait_mean
from lowload import first_order, Mix
HI=[(0.9,1.2484),(0.92,1.616),(0.94,2.2719),(0.95,2.7695)]
LO=[(0.05,0.0),(0.08,0.0),(0.11,0.0),(0.15,2.3172e-07)]
MID=[0.3,0.35,0.4,0.45,0.5,0.55,0.6,0.65,0.7,0.75,0.8]
def make(k,p,ra,c,vfam='gamma',ufam='gamma'):
    a=1/((1-p)+p*ra); b=ra*a
    if ufam=='gamma': U=stats.gamma(k,scale=1/k)
    elif ufam=='norm': U=stats.norm(1,1/np.sqrt(k))
    elif ufam=='lognorm': s=np.sqrt(np.log(1+1/k)); U=stats.lognorm(s,scale=np.exp(-s*s/2))
    if vfam=='gamma': V=Mix(p,stats.gamma(1/c**2,scale=a*c**2),stats.gamma(1/c**2,scale=b*c**2))
    elif vfam=='lognorm': V=Mix(p,stats.lognorm(c,scale=a*np.exp(-c*c/2)),stats.lognorm(c,scale=b*np.exp(-c*c/2)))
    elif vfam=='norm': V=Mix(p,stats.norm(a,a*c),stats.norm(b,b*c))
    return U,V,(a,b)
def W(U,V,rho,h=None,key=None):
    if h is None: h=0.01 if rho>=0.85 else 0.004
    return wait_mean(U.pdf,(1e-6,2.8),V.pdf,(0.3,3.8),rho,h=h,key=key)
