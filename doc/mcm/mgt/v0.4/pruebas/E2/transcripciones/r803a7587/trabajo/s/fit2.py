import numpy as np,pandas as pd,pickle
from scipy.optimize import least_squares
b=pd.read_csv('bajo.csv');a=pd.read_csv('alto.csv');z=pd.read_csv('zona_x.csv',dtype=str)
x=np.r_[b.x,a.x];y=np.r_[b.y,a.y];xz=z.x.astype(float).values
E=np.exp
models={
'mm_inhn_m':(lambda p,x:E(p[0])*x/(E(p[1])+x)/(1+(x/E(p[2]))**p[3])**p[4],[1.6,-1.4,0,1.6,1]),
'haldane_n':(lambda p,x:E(p[0])*x/(E(p[1])+x+(x/E(p[2]))**p[3]),[1.5,-1.5,0,2.5]),
'mm2_inh':(lambda p,x:E(p[0])*x/(E(p[1])+x)/(E(p[2])+x)*E(p[2])/(1+(x/E(p[3]))**p[4]),[1.6,-1.4,1,0,1.6]),
'rat_2_2sum':(lambda p,x:(E(p[0])*x/(E(p[1])+x)/(1+(x/E(p[2]))**2)+E(p[3])*x/(E(p[4])+x)/(1+x/E(p[2]))),[1,-1,0,0,-1]),
}
res=pickle.load(open('s/res.pkl','rb'))
for k,(f,p0) in models.items():
  best=None
  for s in range(60):
    pp=np.array(p0)+np.random.default_rng(s).normal(0,0.7 if s else 0,len(p0))
    try: r=least_squares(lambda p:np.log(f(p,x))-np.log(y),pp,max_nfev=20000)
    except Exception: continue
    if not np.all(np.isfinite(r.fun)): continue
    if best is None or r.cost<best.cost: best=r
  n=len(y);rss=2*best.cost;kk=len(p0)
  aic=n*np.log(rss/n)+2*kk;bic=n*np.log(rss/n)+kk*np.log(n)
  pz=f(best.x,xz);res[k]=(aic,bic,pz,best.x)
  print(f"{k:16s} rms={np.sqrt(rss/n):.4f} aic={aic:.1f} bic={bic:.1f} p={np.round(best.x,3)}")
lx=np.log(x);ly=np.log(y)
for d in (2,3,4,5):
  c=np.polyfit(lx,ly,d);r=np.polyval(c,lx)-ly;rss=(r**2).sum();n=len(y)
  aic=n*np.log(rss/n)+2*(d+1)
  pz=E(np.polyval(c,np.log(xz)));res[f'poly{d}']=(aic,None,pz,c)
  print(f"poly{d} rms={np.sqrt(rss/n):.4f} aic={aic:.1f}")
pickle.dump(res,open('s/res2.pkl','wb'))
for k,v in res.items(): print(f"{k:16s}",np.round(v[2],3))
