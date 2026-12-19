import numpy as np, pandas as pd
from scipy.optimize import least_squares
lo=pd.read_csv('regimen_bajo.csv'); hi=pd.read_csv('regimen_alto.csv'); d=pd.concat([lo,hi])
x=d.x.values; y=d.y.values; z=d.z.values
xz=pd.read_csv('zona_x.csv').x.values
def biq(p,x):
    s=1j*x; n0,n1,n2,d1,d2=p
    return (n0+n1*s+n2*s*s)/(1+d1*s+d2*s*s)
def res(p,f,sg):
    h=f(p,x); return np.concatenate([(np.abs(h)-y)/(0.01*y),(sg*np.angle(h)-z)/(0.01*np.abs(z))])
for sg in [1,-1]:
  best=None
  rng=np.random.default_rng(1)
  for k in range(400):
    p0=[0.6,rng.normal(0,1)*10**rng.uniform(-3,0),1.2*10**rng.uniform(-5,-2),rng.normal(0,1)*10**rng.uniform(-3,0),10**rng.uniform(-5,-2)]
    p0[2]=1.2*p0[4]
    try: r=least_squares(lambda p:res(p,biq,sg),p0,x_scale='jac',max_nfev=3000)
    except Exception: continue
    if best is None or r.cost<best.cost: best=r
  p=best.x; print(sg,'chi2/n',2*best.cost/160,p, np.roots([p[2],p[1],p[0]]), np.roots([p[4],p[3],1]))
  h=biq(p,xz); print(np.round(np.abs(h),4)); np.save(f'w/y_ap{sg}.npy',np.abs(h))
