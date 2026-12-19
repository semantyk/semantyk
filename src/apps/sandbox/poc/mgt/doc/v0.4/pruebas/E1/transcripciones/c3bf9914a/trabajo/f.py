import numpy as np, pandas as pd
from scipy.optimize import least_squares
b=pd.read_csv('regimen_bajo.csv');a=pd.read_csv('regimen_alto.csv');z=pd.read_csv('zona_x.csv')
x=np.r_[b.x,a.x];y=np.r_[b.y,a.y];lx=np.log(x);ly=np.log(y)
def m1(p,lx): lA,al,lx0,bb,c=p; return lA-al*lx-c*np.log1p(np.exp(bb*(lx-lx0)))
def m2(p,lx): lA,al,lx0,bb=p; return lA-al*lx-np.log1p(np.exp(bb*(lx-lx0)))
def m3(p,lx): lA,al,lx0,be=p; return lA-al*lx-np.exp(be*(lx-lx0))  # stretched exp
def m4(p,lx): # sum of two power laws in denominator: y = 1/(B1 x^a1 + B2 x^a2)
    l1,a1,l2,a2=p; return -np.logaddexp(l1+a1*lx,l2+a2*lx)
def m5(p,lx): # y=1/(B1 x^a1 + B2 x^a2)^? general: (u^s+v^s)^(-1/s)
    l1,a1,l2,a2,s=p; return -np.logaddexp(s*(l1+a1*lx),s*(l2+a2*lx))/s
res={}
for name,m,p0 in [('m1',m1,[6,.75,3.5,2,1.3]),('m2',m2,[6,.75,3.5,2.7]),('m3',m3,[6,.75,4,.5]),('m4',m4,[-6,.75,-17,3.4]),('m5',m5,[-6,.75,-17,3.5,1])]:
    best=None
    for t in range(30):
        pp=np.array(p0)*(1+0.3*np.random.randn(len(p0))) if t else np.array(p0,float)
        try:
            r=least_squares(lambda p:m(p,lx)-ly,pp,method='lm',max_nfev=20000)
        except Exception as e: continue
        if best is None or r.cost<best.cost: best=r
    r=best;rms=np.sqrt(np.mean(r.fun**2))
    print(name,np.round(r.x,4),'rms',rms,'rmsLo',np.sqrt(np.mean(r.fun[:40]**2)),'rmsHi',np.sqrt(np.mean(r.fun[40:]**2)))
    res[name]=np.exp(m(r.x,np.log(z.x.values)))
import json
P=np.array(list(res.values()))
print(np.round(P.T,4))
np.save('preds.npy',P)
