import numpy as np,pandas as pd
from scipy.optimize import least_squares
b=pd.read_csv('regimen_bajo.csv');a=pd.read_csv('regimen_alto.csv');z=pd.read_csv('zona_x.csv')
x=np.r_[b.x,a.x];y=np.r_[b.y,a.y];lx=np.log(x);ly=np.log(y);zx=np.log(z.x.values)
def m(lA,al,p,l0,s,lx): return lA-al*lx-p*np.logaddexp(0,s*(lx-l0))
base=None
for s in [1,1.5,1.75,2,2.25,2.5,3,4]:
    r=least_squares(lambda q:m(q[0],q[1],q[2],q[3],s,lx)-ly,[6,.75,1.3,4.2])
    chi=np.sum((r.fun/0.01)**2); pr=np.exp(m(*r.x,s,zx))
    if s==2: base=pr
    print(s,r.x.round(4),'hiSlope',round(r.x[1]+s*r.x[2],3),'chi2',round(chi,1),pr[[0,8,12,16,24]].round(3))
# fixed rational
for (al,s,p) in [(0.75,2,4/3),(0.75,2,1.35)]:
    r=least_squares(lambda q:m(q[0],al,p,q[1],s,lx)-ly,[6,4.2])
    print(al,s,p,r.x,'chi2',np.sum((r.fun/0.01)**2).round(1),np.exp(m(r.x[0],al,p,r.x[1],s,zx))[[0,8,12,16,24]].round(3))
