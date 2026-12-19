import numpy as np,pandas as pd
from scipy.optimize import least_squares
exec(open('s/models.py').read())
b=pd.read_csv('bajo.csv');a=pd.read_csv('alto.csv')
x=np.r_[b.x,a.x];y=np.r_[b.y,a.y]
for h in (3,4):
  tr=np.r_[np.arange(0,12-h),np.arange(12+h,24)];te=np.r_[np.arange(12-h,12),np.arange(12,12+h)]
  print('hold',h)
  for k,(f,p0) in M.items():
    best=None
    for s in range(30):
      pp=np.array(p0)+np.random.default_rng(s).normal(0,0.7 if s else 0,len(p0))
      try: r=least_squares(lambda p:np.log(f(p,x[tr]))-np.log(y[tr]),pp,max_nfev=10000)
      except Exception: continue
      if not np.all(np.isfinite(r.fun)): continue
      if best is None or r.cost<best.cost: best=r
    e=f(best.x,x[te])/y[te]-1
    print(f" {k:14s} trrms={np.sqrt(2*best.cost/len(tr)):.4f} test err low={np.round(e[:h],3)} high={np.round(e[h:],3)} mean|e|={np.abs(e).mean():.3f}")
