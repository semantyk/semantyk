import numpy as np
from scipy import stats
def ylow(rho,k,p=0.1805,a=0.7639,c=0.0592):
    b=(1-(1-p)*a)/p
    tot=0
    for m,w in ((a,1-p),(b,p)):
        V=stats.gamma(1/c**2,scale=m*c**2)
        vs=np.linspace(V.ppf(1e-13),V.ppf(1-1e-13),3001)
        U=stats.gamma(k,scale=1/k)
        g=np.array([np.trapezoid(U.cdf(np.linspace(0,rho*vv,600)),np.linspace(0,rho*vv,600))/rho for vv in vs])
        # also event prob
        pe=np.array([U.cdf(rho*vv) for vv in vs])
        tot+=w*np.array([np.trapezoid(V.pdf(vs)*g,vs),np.trapezoid(V.pdf(vs)*pe,vs)])
    return tot
for k in [16,17,18,19,20,21,22,24]:
    a=ylow(0.15,k); b=ylow(0.11,k)
    print(k,'y15=%.3g events15=%.3g  y11=%.3g events11=%.3g'%(a[0],a[1]*1e7,b[0],b[1]*1e7))
