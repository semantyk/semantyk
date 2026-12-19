import numpy as np,pandas as pd
from scipy.optimize import least_squares
D='/tmp/e1/c212d04df/'
lo=pd.read_csv(D+'regimen_bajo.csv');hi=pd.read_csv(D+'regimen_alto.csv');z=pd.read_csv(D+'zona_x.csv')
x=np.r_[lo.x,hi.x];y=np.r_[lo.y,hi.y];lx=np.log(x);ly=np.log(y)
def gen(p,lx):
    lA,a,lB,b,ln=p; n=np.exp(ln)
    t1=n*(lA-a*lx); t2=n*(lB-b*lx)
    return np.logaddexp(t1,t2)/n
def add(p,lx): return gen(list(p)+[0.0],lx)
r=least_squares(lambda p: add(p,lx)-ly,[2,1.6,3,0.8]); print('add',r.x, np.std(r.fun)); pa=r.x
best=None
for n0 in [-2,-1,0,1,2]:
  for a0 in [1.6,1.8,2]:
    for b0 in [0.5,0.67,0.8]:
      try:
        r=least_squares(lambda p: gen(p,lx)-ly,[2,a0,3,b0,n0])
      except Exception: continue
      if best is None or r.cost<best.cost: best=r
print('gen',best.x,np.exp(best.x[4]),np.std(best.fun))
J=best.jac; cov=np.linalg.inv(J.T@J)*np.var(best.fun); print('se',np.sqrt(np.diag(cov)))
# residual pattern
for name,f in [('add',lambda l: add(pa,l)),('gen',lambda l: gen(best.x,l))]:
  res=ly-f(lx); print(name,'lo',np.std(res[:len(lo)]),'hi',np.std(res[len(lo):]))
zx=np.log(z.x.values)
print(np.c_[z.x, np.exp(add(pa,zx)), np.exp(gen(best.x,zx))])
np.save(D+'w/best.npy',best.x)
