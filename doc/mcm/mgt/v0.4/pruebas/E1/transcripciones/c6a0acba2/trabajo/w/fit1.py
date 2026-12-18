import numpy as np, pandas as pd
from scipy.optimize import least_squares
lo=pd.read_csv('regimen_bajo.csv'); hi=pd.read_csv('regimen_alto.csv'); d=pd.concat([lo,hi])
x=d.x.values; y=d.y.values; z=d.z.values
def H(p,x,mode):
    c=p[0]; K=(len(p)-1)//2
    h=c+0j
    for k in range(K):
        b=p[1+2*k]; t=np.exp(p[2+2*k])
        h=h+b/(1+1j*x*t)
    return h
for mode in ['reim','absphase']:
  for K in [2,3]:
    best=None
    for s in range(200):
        rng=np.random.default_rng(s)
        p0=np.concatenate([[1.2],np.ravel([[rng.normal(0,1),rng.uniform(-8,3)] for _ in range(K)])])
        def res(p):
            h=H(p,x,mode)
            if mode=='reim': Y,Z=h.real,h.imag
            else: Y,Z=np.abs(h),np.angle(h)
            return np.concatenate([(Y-y)/(0.01*y),(Z-z)/(0.01*np.abs(z))])
        try:
            r=least_squares(res,p0)
        except Exception: continue
        if best is None or r.cost<best.cost: best=r
    print(mode,K,2*best.cost/(4*len(x)),best.x)
