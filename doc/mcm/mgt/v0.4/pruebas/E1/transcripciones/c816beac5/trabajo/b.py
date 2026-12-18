import numpy as np,pandas as pd
from scipy.optimize import least_squares
lo=pd.read_csv('regimen_bajo.csv');hi=pd.read_csv('regimen_alto.csv');z=pd.read_csv('zona_x.csv')
d=pd.concat([lo,hi]);lx=np.log(d.x.values);ly=np.log(d.y.values)
def mod(p,lx):
    lA,a,lB,b,ln=p; n=np.exp(ln)
    t1=lA-a*lx; t2=lB-b*lx
    # (y1^n + y2^n)^(1/n) in log
    return np.logaddexp(n*t1,n*t2)/n
for fixn in [True,False]:
  best=None
  for a0 in [1.6,2.0,2.5]:
   for b0 in [0.5,0.7,0.8]:
    p0=[2.16-1.0,a0,2.76,b0,0.0]
    f=lambda p:(mod(np.r_[p,0.0] if fixn else p,lx)-ly)
    r=least_squares(f,p0[:4] if fixn else p0)
    if best is None or r.cost<best.cost: best=r
  r=best;res=r.fun
  print('fixn',fixn,r.x,'rms',res.std(),'lo',res[:len(lo)].std(),'hi',res[len(lo):].std())
  p=np.r_[r.x,0.0] if fixn else r.x
  print(np.exp(mod(p,np.log(z.x.values))))
