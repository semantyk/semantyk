import numpy as np, pandas as pd
from scipy.optimize import least_squares
b=pd.read_csv('regimen_bajo.csv');a=pd.read_csv('regimen_alto.csv');z=pd.read_csv('zona_x.csv')
x=np.r_[b.x,a.x];y=np.r_[b.y,a.y];lx=np.log(x);ly=np.log(y);lz=np.log(z.x.values)
def m1(p,bb,lx): lA,al,lx0,c=p; return lA-al*lx-c*np.log1p(np.exp(bb*(lx-lx0)))
ref=None
for bb in [0.5,0.75,1,1.25,1.5,1.75,2,2.5,3,4,6]:
    r=least_squares(lambda p:m1(p,bb,lx)-ly,[6,.75,4.2,3/bb],method='lm',max_nfev=20000)
    pr=np.exp(m1(r.x,bb,lz))
    if ref is None: ref=pr
    print(bb,np.round(r.x,4),'hi slope',round(r.x[1]+bb*r.x[3],4),'chi2',round(np.sum((r.fun/0.01)**2),1),'pred mid',np.round(pr[[0,12,24]],4))
