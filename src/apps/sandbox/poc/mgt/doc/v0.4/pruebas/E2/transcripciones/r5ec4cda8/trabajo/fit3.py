import numpy as np, pandas as pd
from scipy.optimize import least_squares
b=pd.read_csv('bajo.csv'); a=pd.read_csv('alto.csv'); z=pd.read_csv('zona_x.csv',dtype=str)
x=np.r_[b.x,a.x]; y=np.r_[b.y,a.y]; ly=np.log(y); zx=z.x.astype(float).values
E=np.exp
M={
 'R3':(lambda q,x: E(q[0])*x/(1+E(q[1])*x+E(q[2])*x**2+E(q[3])*x**3),[3,1,1,0]),
 'R3b':(lambda q,x: E(q[0])*x*(1+E(q[4])*x)/(1+E(q[1])*x+E(q[2])*x**2+E(q[3])*x**3),[3,1,1,0,0]),
 'twoMM':(lambda q,x: E(q[0])*x/(1+x/E(q[1]))/(1+(x/E(q[2]))**2)+E(q[3])*x/(1+x/E(q[4])),[3,-1.4,0,0,0]),
 'logpoly':(lambda q,x: E(q[0]+q[1]*np.log(x)+q[2]*np.log(x)**2+q[3]*np.log(x)**3),[1,0,-.2,0]),
}
for n,(f,p0) in M.items():
  best=None
  for s in range(40):
    st=np.array(p0)+np.random.default_rng(s).normal(0,0.8 if s else 0,len(p0))
    with np.errstate(all='ignore'):
      try: r=least_squares(lambda p: np.log(f(p,x))-ly, st, max_nfev=20000)
      except Exception: continue
    if not np.all(np.isfinite(r.fun)): continue
    if best is None or r.cost<best.cost: best=r
  r=best;k=len(p0);ssr=2*r.cost;N=len(x)
  aicc=N*np.log(ssr/N)+2*k+2*k*(k+1)/(N-k-1)
  print(n,'rms%',round(100*np.sqrt(ssr/N),2),'aicc',round(aicc,1),np.round(r.x,3)); print('  pred',np.round(f(r.x,zx),3))
