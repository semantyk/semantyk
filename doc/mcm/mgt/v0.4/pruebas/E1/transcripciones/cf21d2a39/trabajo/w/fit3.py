import numpy as np, pandas as pd, sys
from scipy.optimize import least_squares
lo=pd.read_csv('regimen_bajo.csv'); hi=pd.read_csv('regimen_alto.csv'); d=pd.concat([lo,hi])
x=d.x.values;y=d.y.values;z=d.z.values
zx=pd.read_csv('zona_x.csv').x.values
kind=sys.argv[1]; n=int(sys.argv[2]); ns=int(sys.argv[3])
def F(p,x):
    if kind=='rat':  # f = K prod (1+i x tz)/(1+ i x tp); y=|f| z=arg
        K=p[0]; lf=np.log(K)+0j
        for k in range(n):
            tz,tp=np.exp(p[1+2*k]),np.exp(p[2+2*k])
            lf=lf+np.log(1+1j*x*tz)-np.log(1+1j*x*tp)
        return lf
    if kind=='logdeb':
        lf=p[0]+0j
        for k in range(n):
            a,lt=p[1+2*k],p[2+2*k]; lf=lf+a/(1+1j*x*np.exp(lt))
        return lf
def res(p):
    lf=F(p,x); return np.r_[(lf.real-np.log(y))/0.01,(lf.imag-z)/(0.01*np.abs(z))]
best=None
for s in range(ns):
    rng=np.random.default_rng(s)
    if kind=='rat': p0=[0.6]+list(rng.uniform(-9,3,2*n))
    else: p0=[np.log(1.2)]+[v for k in range(n) for v in (rng.normal(0,0.5),rng.uniform(-9,3))]
    lb=[1e-6 if kind=='rat' else -np.inf]+[-20]*(2*n); ub=[np.inf]+[20]*(2*n)
    if kind=='logdeb': lb=[-np.inf]+[-np.inf,-20]*n
    try:r=least_squares(res,p0,bounds=(lb,ub))
    except Exception: continue
    if best is None or r.cost<best.cost: best=r
r=best.fun*0.01
print(kind,n,np.round(best.x,4),'chi2/N',2*best.cost/160,'ylo',np.sqrt(np.mean(r[:40]**2)),'yhi',np.sqrt(np.mean(r[40:80]**2)),'zlo',np.sqrt(np.mean(r[80:120]**2)),'zhi',np.sqrt(np.mean(r[120:]**2)))
lf=F(best.x,zx); print(' y',np.round(np.exp(lf.real),4)); print(' z',np.round(lf.imag,4))
np.save(f'w/p_{kind}{n}.npy',best.x)
