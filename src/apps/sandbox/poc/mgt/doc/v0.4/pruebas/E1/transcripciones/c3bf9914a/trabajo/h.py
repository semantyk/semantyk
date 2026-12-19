import numpy as np, pandas as pd
from scipy.optimize import least_squares
from scipy.special import erf
b=pd.read_csv('regimen_bajo.csv');a=pd.read_csv('regimen_alto.csv');z=pd.read_csv('zona_x.csv')
x=np.r_[b.x,a.x];y=np.r_[b.y,a.y];lx=np.log(x);ly=np.log(y);lz=np.log(z.x.values)
# slope transition: dly/dlx = -a - D*S((lx-l0)/w), integrate analytic
def G_logistic(t): return np.logaddexp(0,t)          # integral of sigmoid
def G_erf(t): return 0.5*(t+ t*erf(t/np.sqrt(2)) + np.sqrt(2/np.pi)*np.exp(-t*t/2))  # integral of Phi
def G_alg(t): return 0.5*(t+np.sqrt(1+t*t))  # integral of (1+t/sqrt(1+t^2))/2
def G_atan(t): return 0.5*t + (t*np.arctan(t)-0.5*np.log1p(t*t))/np.pi  # integral of 1/2+atan/pi
fams={'logistic':G_logistic,'erf':G_erf,'alg':G_alg,'atan':G_atan}
for n,G in fams.items():
    def m(p,lx): lA,al,D,l0,w=p; return lA-al*lx-D*w*G((lx-l0)/w)
    best=None
    for t in range(40):
        p0=np.array([6,.75,2.7,4.2,0.5])*(1+0.2*np.random.randn(5)) if t else np.array([6,.75,2.7,4.2,0.5])
        try: r=least_squares(lambda p:m(p,lx)-ly,p0,method='lm',max_nfev=20000)
        except: continue
        if best is None or r.cost<best.cost: best=r
    r=best;pr=np.exp(m(r.x,lz))
    print(n,np.round(r.x,4),'chi2',round(np.sum((r.fun/0.01)**2),1),np.round(pr[[0,6,12,18,24]],4))
    np.save('pred_'+n+'.npy',pr)
