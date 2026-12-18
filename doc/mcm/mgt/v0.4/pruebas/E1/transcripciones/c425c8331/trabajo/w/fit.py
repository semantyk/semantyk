import numpy as np, pandas as pd
from scipy.optimize import least_squares
d=pd.concat([pd.read_csv('/tmp/e1/c425c8331/regimen_bajo.csv'),pd.read_csv('/tmp/e1/c425c8331/regimen_alto.csv')])
x=d.x.values;y=d.y.values;z=d.z.values
def G(p,x,nz,np_):
    K=np.exp(p[0]); s=1j*x
    g=K*np.ones_like(s)
    for i in range(nz): g*= (1+s/np.exp(p[1+i]))
    for i in range(np_): g/= (1+s/np.exp(p[1+nz+i]))
    return g
def res(p,nz,np_,mode):
    g=G(p,x,nz,np_)
    if mode=='mp': return np.r_[(np.abs(g)-y)/y/0.01,(np.angle(g)-z)/np.abs(z)/0.01]
    else: return np.r_[(g.real-y)/y/0.01,(g.imag-z)/np.abs(z)/0.01]
rng=np.random.default_rng(0)
for mode in ['mp','ri']:
  for nz,np_ in [(1,1),(1,2),(2,2),(2,3),(3,3)]:
    best=None
    for t in range(300):
        p0=np.r_[np.log(0.6),rng.uniform(-4,10,nz+np_)]
        try: r=least_squares(res,p0,args=(nz,np_,mode))
        except: continue
        if best is None or r.cost<best.cost: best=r
    print(mode,nz,np_,2*best.cost/160, np.exp(best.x).round(4))
