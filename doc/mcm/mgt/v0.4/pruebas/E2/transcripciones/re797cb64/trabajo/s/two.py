import pandas as pd,numpy as np
from scipy.optimize import least_squares
b=pd.read_csv('/tmp/e2/re797cb64/bajo.csv');a=pd.read_csv('/tmp/e2/re797cb64/alto.csv')
zx=pd.read_csv('/tmp/e2/re797cb64/zona_x.csv').x.values
x=np.r_[b.x,a.x];ly=np.log(np.r_[b.y,a.y]);E=np.exp
def hal(V,K,Ki,x): return V*x/(K+x+x**2/Ki)
M={'sum2hal':(lambda p,x: np.log(hal(E(p[0]),E(p[1]),E(p[2]),x)+hal(E(p[3]),E(p[4]),E(p[5]),x)),6),
   'prod_hal_inh':(lambda p,x: np.log(hal(E(p[0]),E(p[1]),E(p[2]),x)/(1+x/E(p[3]))),4),
   'mm_x_pow_inh_sum':(lambda p,x: np.log(E(p[0])*x/(E(p[1])+x)/(1+(x/E(p[2]))**2)+E(p[3])*x/(E(p[4])+x)/(1+(x/E(p[5]))**2)),6)}
for k,(f,kp) in M.items():
  best=None
  for t in range(300):
    p=np.random.default_rng(t).normal(0,1.5,kp)
    with np.errstate(all='ignore'):
      try: r=least_squares(lambda p:(f(p,x)-ly)/0.015,p,max_nfev=5000)
      except Exception: continue
    if np.isfinite(r.cost) and (best is None or r.cost<best.cost): best=r
  print(k,round(2*best.cost,2),'AIC',round(2*best.cost+2*kp,2),np.round(best.x,2));print('  ',np.round(E(f(best.x,zx)),3))
