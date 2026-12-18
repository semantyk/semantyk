import numpy as np, pandas as pd
from scipy.optimize import least_squares
b=pd.read_csv('bajo.csv');a=pd.read_csv('alto.csv');z=pd.read_csv('zona_x.csv')
X=np.r_[b.x,a.x];Y=np.r_[b.y,a.y];lY=np.log(Y);lz=np.log(z.x.values)
def M(name):
    if name=='haldane':
        f=lambda p,x: p[0]+np.log(x)-np.log(np.exp(p[1])+x+x**2/np.exp(p[2])); p0=[0,-2,0]
    if name=='genhal':
        f=lambda p,x: p[0]+np.log(x)-np.log(np.exp(p[1])+x+(x/np.exp(p[2]))**p[3]); p0=[0,-2,0,2]
    if name=='hillinh':
        f=lambda p,x: p[0]+p[3]*np.log(x)-np.log(np.exp(p[1]*p[3])+x**p[3]) - np.log(1+(x/np.exp(p[2]))**p[4]); p0=[0,-2,0,1,1.5]
    if name=='mmexp':
        f=lambda p,x: p[0]+np.log(x)-np.log(np.exp(p[1])+x)-x/np.exp(p[2]); p0=[0,-2,1]
    if name=='mm_inh2':
        f=lambda p,x: p[0]+np.log(x)-np.log(np.exp(p[1])+x)-np.log(1+(x/np.exp(p[2]))**p[3]); p0=[0,-2,0,1]
    if name=='pow2':
        f=lambda p,x: p[0]+p[1]*np.log(x)-np.log(1+(x/np.exp(p[2]))**p[3]); p0=[0,0.9,0,2.5]
    if name=='twoproc':  # 1/y = a/x + b + c x + d x^2
        f=lambda p,x: -np.log(np.exp(p[0])/x+np.exp(p[1])+np.exp(p[2])*x+np.exp(p[3])*x**2); p0=[-3,0,0,-2]
    if name=='quadlog':
        f=lambda p,x: np.polyval(p,np.log(x)); p0=[0,0,0,0]
    return f,p0
res={}
for n in ['haldane','genhal','hillinh','mmexp','mm_inh2','pow2','twoproc','quadlog']:
    f,p0=M(n)
    r=least_squares(lambda p:(f(p,X)-lY)/0.015,p0,max_nfev=20000)
    chi=np.sum(r.fun**2); k=len(p0)
    pred=np.exp(f(r.x,z.x.values)); res[n]=pred
    print(f"{n:9s} chi2={chi:7.2f} k={k} AIC={chi+2*k:7.2f}", np.round(pred,3), np.round(r.x,3))
np.save('res.npy',res)
