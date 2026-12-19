import numpy as np,pandas as pd
from scipy.optimize import least_squares
b=pd.read_csv('regimen_bajo.csv');a=pd.read_csv('regimen_alto.csv');z=pd.read_csv('zona_x.csv')
x=np.r_[b.x,a.x];y=np.r_[b.y,a.y];lx=np.log(x);ly=np.log(y);zx=np.log(z.x.values)
def m(q,lx): lA,al,p,l0,s=q; return lA-al*lx-p*np.logaddexp(0,s*(lx-l0))
r=least_squares(lambda q:m(q,lx)-ly,[6,.75,1.3,4.2,2]);best=np.exp(m(r.x,zx))
rng=np.random.default_rng(0);P=[]
for i in range(300):
    idx=rng.integers(0,80,80);rr=least_squares(lambda q:m(q,lx[idx])-ly[idx],r.x);P.append(np.exp(m(rr.x,zx)))
P=np.array(P);print('rel sd',(P.std(0)/best).round(3))
pd.DataFrame({'x':z.x,'y':best}).to_csv('resp.csv',index=False)
print(r.x)
