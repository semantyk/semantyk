import numpy as np, pandas as pd, json
from scipy.optimize import least_squares
b=pd.read_csv('bajo.csv'); a=pd.read_csv('alto.csv'); z=pd.read_csv('zona_x.csv',dtype=str)
x=np.r_[b.x,a.x]; y=np.r_[b.y,a.y]; ly=np.log(y); zx=z.x.astype(float).values
E=np.exp
M={
 'hn':(lambda q,x: E(q[0])*x/(E(q[1])+x+(x/E(q[2]))**E(q[3])),[1.5,-1.5,0,1]),
 'gB':(lambda q,x: E(q[0])*x/((1+x/E(q[1]))*(1+(x/E(q[2]))**E(q[3]))),[3,-1.4,0,0.5]),
 'gBh':(lambda q,x: E(q[0])*x**E(q[4])/((1+(x/E(q[1]))**E(q[4]))*(1+(x/E(q[2]))**E(q[3]))),[3,-1.4,0,0.5,0]),
 'hnh':(lambda q,x: E(q[0])*x**E(q[4])/(E(q[1])+x**E(q[4])+(x/E(q[2]))**E(q[3])),[1.5,-1.5,0,1,0]),
 'gC':(lambda q,x: E(q[0])*x/(1+x/E(q[1]))/(1+x/E(q[2]))**E(q[3]),[3,-1.4,0,0.5]),
 'gD':(lambda q,x: E(q[0])*x/(1+x/E(q[1]))*E(-(x/E(q[2]))**E(q[3])),[3,-1.4,0,-1]),
}
out={}
for n,(f,p0) in M.items():
  best=None
  for s in range(30):
    st=np.array(p0)+np.random.default_rng(s).normal(0,0.7 if s else 0,len(p0))
    try:
      r=least_squares(lambda p: np.log(f(p,x))-ly, st, max_nfev=20000)
    except Exception: continue
    if not np.all(np.isfinite(r.fun)): continue
    if best is None or r.cost<best.cost: best=r
  r=best; k=len(p0); ssr=2*r.cost; N=len(x)
  aicc=N*np.log(ssr/N)+2*k+2*k*(k+1)/(N-k-1)
  pr=f(r.x,zx); out[n]=(aicc,pr,r)
  print(n,'rms%',round(100*np.sqrt(ssr/N),2),'aicc',round(aicc,1),'chi2',round(ssr/0.015**2,1),'params',np.round(E(r.x),4))
  print('  pred',np.round(pr,3))
np.save('preds.npy',{k:(v[0],v[1],v[2].x) for k,v in out.items()},allow_pickle=True)
