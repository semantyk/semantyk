import numpy as np, pandas as pd, sys
from scipy.optimize import least_squares
lo=pd.read_csv('../regimen_bajo.csv'); hi=pd.read_csv('../regimen_alto.csv'); zx=pd.read_csv('../zona_x.csv').x.values
d=pd.concat([lo,hi]); x=d.x.values; y=d.y.values; z=d.z.values
def F(p,w,n):
    s=1j*w; K=p[0]; tz=10**p[1:n+1]; tp=10**p[n+1:]
    f=K*np.ones_like(s)
    for t in tz: f=f*(1+s*t)
    for t in tp: f=f/(1+s*t)
    return f
def res(p,n):
    f=F(p,x,n)
    return np.r_[(np.abs(f)-y)/(0.01*y),(np.angle(f)-z)/(0.01*np.abs(z))]
rng=np.random.default_rng(1)
n=int(sys.argv[1])
best=None
for t in range(int(sys.argv[2])):
    p0=np.r_[0.6,rng.uniform(-4,1,2*n)]
    r=least_squares(res,p0,args=(n,),max_nfev=2000)
    if best is None or r.cost<best.cost: best=r
print(n,2*best.cost/(160-len(best.x)),best.x)
f=F(best.x,zx,n); print(np.round(np.abs(f),4))
np.save(f'mp_{n}.npy',best.x)
