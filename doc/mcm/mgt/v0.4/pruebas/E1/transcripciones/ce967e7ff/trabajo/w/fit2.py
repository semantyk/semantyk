import numpy as np, pandas as pd
from scipy.optimize import least_squares
d=pd.concat([pd.read_csv('/tmp/e1/ce967e7ff/regimen_bajo.csv'),pd.read_csv('/tmp/e1/ce967e7ff/regimen_alto.csv')])
x,y,z=d.x.values,d.y.values,d.z.values
zx=pd.read_csv('/tmp/e1/ce967e7ff/zona_x.csv').x.values
# lnH = c + sum a_k ln(1+i x tau_k)
def lnH(p,x,n,fixed):
    L=p[0]+0j
    for k in range(n):
        a = fixed[k] if fixed is not None else p[1+2*k]
        lt = p[2+2*k] if fixed is None else p[1+k]
        L=L+a*np.log(1+1j*x*np.exp(lt))
    return L
def res(p,n,fixed):
    L=lnH(p,x,n,fixed)
    return np.r_[(np.exp(L.real)-y)/(0.01*y),(L.imag-z)/(0.01*np.abs(z))]
rng=np.random.default_rng(1)
import itertools
for n in [2,3,4]:
  for fixed in [None]+[list(s) for s in itertools.product([1,-1],repeat=n) if sum(s)==0]:
    bb=None
    for t in range(15):
        if fixed is None: p0=np.r_[np.log(0.6),np.concatenate([[rng.normal(0,1),rng.uniform(-9,3)] for k in range(n)])]
        else: p0=np.r_[np.log(0.6),rng.uniform(-9,3,n)]
        try: r=least_squares(res,p0,args=(n,fixed),max_nfev=500)
        except Exception: continue
        if bb is None or r.cost<bb.cost: bb=r
    chi=2*bb.cost/(160-len(bb.x))
    print(n,fixed,round(chi,3),np.round(bb.x,3))
    print(' pred',np.round(np.exp(lnH(bb.x,zx,n,fixed).real),4))
