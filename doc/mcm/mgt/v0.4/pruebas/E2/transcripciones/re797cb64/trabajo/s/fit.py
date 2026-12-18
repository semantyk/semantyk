import pandas as pd,numpy as np
from scipy.optimize import least_squares
b=pd.read_csv('/tmp/e2/re797cb64/bajo.csv');a=pd.read_csv('/tmp/e2/re797cb64/alto.csv')
z=pd.read_csv('/tmp/e2/re797cb64/zona_x.csv',dtype=str)
zx=z.x.astype(float).values
x=np.r_[b.x,a.x];y=np.r_[b.y,a.y];ly=np.log(y)
E=np.exp
M={
'haldane':(lambda p,x: p[0]+np.log(x)-np.log(E(p[1])+x+x**2/E(p[2])),[0,-1,0]),
'gen_haldane':(lambda p,x: p[0]+np.log(x)-np.log(E(p[1])+x+x**p[3]/E(p[2])),[0,-1,0,2]),
'mm_hill_inh':(lambda p,x: p[0]+np.log(x)-np.log(E(p[1])+x)-np.log1p((x/E(p[2]))**p[3]),[0,-1,0,1.5]),
'powpow':(lambda p,x: p[0]+p[1]*np.log(x)-np.log1p((x/E(p[2]))**p[3]),[0,0.9,0,2.5]),
'mm_pow_n':(lambda p,x: p[0]+np.log(x)-p[2]*np.log(E(p[1])+x),[0,-1,2.5]),
'three_pole':(lambda p,x: p[0]+np.log(x)-np.log1p(x/E(p[1]))-np.log1p(x/E(p[2]))-np.log1p(x/E(p[3])),[0,-1,0,1]),
'cubic_den':(lambda p,x: p[0]+np.log(x)-np.log(E(p[1])+x+x**2/E(p[2])+x**3/E(p[3])),[0,-1,0,1]),
'two_pole_pow':(lambda p,x: p[0]+p[1]*np.log(x)-np.log1p(x/E(p[2]))-np.log1p(x/E(p[3])),[0,1,-1,1]),
'haldane_pow':(lambda p,x: p[0]+p[1]*np.log(x)-np.log(E(p[2])+x+x**2/E(p[3])),[0,1,-1,0]),
}
res={}
for k,(f,p0) in M.items():
  best=None
  for t in range(40):
    p=np.array(p0,float)+np.random.default_rng(t).normal(0,1,len(p0))*(0 if t==0 else 1)
    try:
      r=least_squares(lambda p:(f(p,x)-ly)/0.015,p,max_nfev=20000)
    except Exception: continue
    if np.isfinite(r.cost) and (best is None or r.cost<best.cost): best=r
  chi2=2*best.cost;n=len(x);kp=len(p0)
  pred=E(f(best.x,zx))
  res[k]=(chi2,kp,pred,best.x)
  print(f'{k:14s} chi2={chi2:7.2f} k={kp} AIC={chi2+2*kp:7.2f} p={np.round(best.x,3)}')
  print('   ',np.round(pred,4))
np.save('/tmp/e2/re797cb64/s/res.npy',res,allow_pickle=True)
