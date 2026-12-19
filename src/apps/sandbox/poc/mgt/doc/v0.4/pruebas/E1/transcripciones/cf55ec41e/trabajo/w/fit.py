import numpy as np, pandas as pd
from scipy.optimize import least_squares
lo=pd.read_csv('../regimen_bajo.csv'); hi=pd.read_csv('../regimen_alto.csv'); zx=pd.read_csv('../zona_x.csv').x.values
d=pd.concat([lo,hi]); x=d.x.values; y=d.y.values; z=d.z.values
def rat(p,w,n,m):
    s=1j*w
    b=p[:n+1]; a=np.r_[1,p[n+1:]]
    N=sum(b[k]*s**k for k in range(n+1)); D=sum(a[k]*s**k for k in range(m+1))
    return N/D
def res(p,mode,n,m):
    f=rat(p,x,n,m)
    if mode=='ri': yy,zz=f.real,f.imag
    else: yy,zz=np.abs(f),np.angle(f)
    return np.r_[(yy-y)/(0.01*y),(zz-z)/(0.01*np.abs(z))]
rng=np.random.default_rng(0)
for mode in ['ri','mp']:
  for n in [1,2,3]:
    m=n
    best=None
    for t in range(300):
        # random positive taus in log space
        sc=10**rng.uniform(-4,1,size=n+m+1)
        p0=rng.normal(size=n+m+1)*sc
        try:
            r=least_squares(res,p0,args=(mode,n,m),x_scale='jac',max_nfev=3000)
        except Exception: continue
        if best is None or r.cost<best.cost: best=r
    f=rat(best.x,zx,n,m)
    yp=f.real if mode=='ri' else np.abs(f)
    print(mode,n,2*best.cost/ (160-len(best.x)), np.round(yp[::3],4))
    np.save(f'p_{mode}_{n}.npy',best.x)
