import numpy as np, pandas as pd
from scipy.optimize import least_squares
b=pd.read_csv('regimen_bajo.csv');a=pd.read_csv('regimen_alto.csv');z=pd.read_csv('zona_x.csv')
x=np.r_[b.x,a.x];y=np.r_[b.y,a.y];lx=np.log(x);ly=np.log(y);lz=np.log(z.x.values)
def m(p,lx): lA,al,lx0,bb,c=p; return lA-al*lx-c*np.log1p(np.exp(bb*(lx-lx0)))
r=least_squares(lambda p:m(p,lx)-ly,[6,.75,4.25,2,1.34],method='lm')
res=r.fun
print('runs sign changes', np.sum(np.diff(np.sign(res[:40]))!=0), np.sum(np.diff(np.sign(res[40:]))!=0))
print('edge residuals lo', np.round(res[35:40],4),' hi',np.round(res[40:45],4))
pr=np.exp(m(r.x,lz))
# bootstrap
rng=np.random.default_rng(0);B=[]
fit=m(r.x,lx)
for i in range(300):
    yb=fit+rng.choice(res,len(res))
    rb=least_squares(lambda p:m(p,lx)-yb,r.x,method='lm');B.append(np.exp(m(rb.x,lz)))
B=np.array(B);print('boot rel sd',np.round((B.std(0)/pr)[[0,6,12,18,24]],4))
pd.DataFrame({'x':z.x,'y':pr}).to_csv('resp1.csv',index=False)
print(open('resp1.csv').read())
