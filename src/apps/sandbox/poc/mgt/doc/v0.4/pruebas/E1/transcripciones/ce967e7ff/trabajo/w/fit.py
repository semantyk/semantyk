import numpy as np, pandas as pd
from scipy.optimize import least_squares
d=pd.concat([pd.read_csv('/tmp/e1/ce967e7ff/regimen_bajo.csv'),pd.read_csv('/tmp/e1/ce967e7ff/regimen_alto.csv')])
x,y,z=d.x.values,d.y.values,d.z.values
zx=pd.read_csv('/tmp/e1/ce967e7ff/zona_x.csv').x.values
def debye(p,x,n):
    H=p[0]+0j
    for k in range(n):
        D,lt=p[1+2*k],p[2+2*k]
        H=H+D/(1+1j*x*np.exp(lt))
    return H
def res(p,n,sgn):
    H=debye(p,x,n)
    return np.r_[(H.real-y)/(0.01*np.abs(y)),(sgn*H.imag-z)/(0.01*np.abs(z))]
best={}
rng=np.random.default_rng(0)
for n in [2,3]:
  for sgn in [1,-1]:
    bb=None
    for t in range(8):
        p0=np.r_[1.2,np.concatenate([[rng.normal(0,2),rng.uniform(-10,5)] for k in range(n)])]
        try: r=least_squares(res,p0,args=(n,sgn),max_nfev=400)
        except Exception: continue
        if bb is None or r.cost<bb.cost: bb=r
    chi=2*bb.cost/(160-len(bb.x))
    print(n,sgn,chi,bb.x, np.exp(bb.x[2::2]))
    best[(n,sgn)]=bb
    print(' pred',np.round(debye(bb.x,zx,n).real,4))
