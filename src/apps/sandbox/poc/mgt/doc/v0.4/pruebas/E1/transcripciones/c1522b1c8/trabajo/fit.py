import numpy as np,pandas as pd
from scipy.optimize import least_squares
b=pd.read_csv('regimen_bajo.csv');a=pd.read_csv('regimen_alto.csv');z=pd.read_csv('zona_x.csv')
x=np.r_[b.x,a.x];y=np.r_[b.y,a.y];lx=np.log(x);ly=np.log(y);zx=z.x.values
def bpl(p,lx):  # lnA, a, b, lnx0, ln s
    lA,al,be,l0,ls=p;s=np.exp(ls)
    return lA-al*lx-(be-al)/s*np.logaddexp(0,s*(lx-l0))
def harm(p,lx): # 1/y = 1/(A x^-a) + 1/(B x^-b) generalized with power s
    lA,al,lB,be,ls=p;s=np.exp(ls)
    t1=-(lA-al*lx);t2=-(lB-be*lx)
    return -np.logaddexp(s*t1,s*t2)/s
def bpl2(p,lx): # 3-segment? lnA,a, b1,lnx1, s1, b2? skip
    pass
models={'bpl':(bpl,[6,0.75,3.4,np.log(70),0]),'harm':(harm,[6,0.75,17,3.4,0])}
res={}
for n,(f,p0) in models.items():
    r=least_squares(lambda p:f(p,lx)-ly,p0,max_nfev=20000)
    rms=np.sqrt(np.mean(r.fun**2));
    print(n,r.x.round(4),'rms',rms.round(5),'rms_lo',np.sqrt(np.mean(r.fun[:40]**2)).round(5),'rms_hi',np.sqrt(np.mean(r.fun[40:]**2)).round(5))
    res[n]=np.exp(f(r.x,np.log(zx)))
    # residual pattern
    print(' resid lo',(r.fun[:40]*100).round(1))
    print(' resid hi',(r.fun[40:]*100).round(1))
for i,xx in enumerate(zx): print(xx,[round(res[k][i],4) for k in res])
