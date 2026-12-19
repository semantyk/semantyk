import numpy as np,pandas as pd
from scipy.optimize import least_squares
b=pd.read_csv('bajo.csv');a=pd.read_csv('alto.csv');z=pd.read_csv('zona_x.csv',dtype=str)
x=np.r_[b.x,a.x];y=np.r_[b.y,a.y];xz=z.x.astype(float).values
E=np.exp
models={
'haldane':(lambda p,x:E(p[0])*x/(E(p[1])+x+x**2/E(p[2])),[0,-1,0]),
'mm_inhn':(lambda p,x:E(p[0])*x/(E(p[1])+x)/(1+(x/E(p[2]))**p[3]),[0,-1,0,1.5]),
'mm_inh_pow':(lambda p,x:E(p[0])*x/(E(p[1])+x)/(1+x/E(p[2]))**p[3],[0,-1,0,1.5]),
'gen_haldane':(lambda p,x:E(p[0])*x/(E(p[1])+x+x**(p[3]+1)/E(p[2])),[0,-1,0,1.5]),
'hill_inhn':(lambda p,x:E(p[0])*x**p[4]/(E(p[1])**p[4]+x**p[4])/(1+(x/E(p[2]))**p[3]),[0,-1,0,1.5,1]),
'hill_inhpow':(lambda p,x:E(p[0])*x**p[4]/(E(p[1])**p[4]+x**p[4])/(1+x/E(p[2]))**p[3],[0,-1,0,1.5,1]),
'two_haldane_sq':(lambda p,x:E(p[0])*x/(E(p[1])+x+x**2/E(p[2])+x**3/E(p[3])),[0,-1,0,1]),
'x_over_quad_mix':(lambda p,x:E(p[0])*x/((E(p[1])+x)*(1+x/E(p[2]))*(1+x/E(p[3]))),[0,-1,0,1]),
'gen_haldane_h':(lambda p,x:E(p[0])*x**p[4]/(E(p[1])+x**p[4]+x**(p[3]+p[4])/E(p[2])),[0,-1,0,1.5,1]),
}
res={}
for k,(f,p0) in models.items():
  best=None
  for s in range(40):
    pp=np.array(p0)+np.random.default_rng(s).normal(0,1 if s else 0,len(p0))
    try:
      r=least_squares(lambda p:np.log(f(p,x))-np.log(y),pp,max_nfev=20000)
    except Exception: continue
    if not np.all(np.isfinite(r.fun)): continue
    if best is None or r.cost<best.cost: best=r
  n=len(y);rss=2*best.cost;kk=len(p0)
  aic=n*np.log(rss/n)+2*kk;bic=n*np.log(rss/n)+kk*np.log(n)
  pz=f(best.x,xz);res[k]=(aic,bic,pz,best.x)
  print(f"{k:16s} rms={np.sqrt(rss/n):.4f} aic={aic:.1f} bic={bic:.1f} p={np.round(best.x,3)}")
import pickle;pickle.dump(res,open('s/res.pkl','wb'))
print('x',np.round(xz,3))
for k,v in res.items(): print(f"{k:16s}",np.round(v[2],3))
