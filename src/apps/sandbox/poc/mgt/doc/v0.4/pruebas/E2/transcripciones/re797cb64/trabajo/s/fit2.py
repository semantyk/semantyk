import pandas as pd,numpy as np
from scipy.optimize import least_squares
b=pd.read_csv('/tmp/e2/re797cb64/bajo.csv');a=pd.read_csv('/tmp/e2/re797cb64/alto.csv')
zx=pd.read_csv('/tmp/e2/re797cb64/zona_x.csv').x.values
x=np.r_[b.x,a.x];ly=np.log(np.r_[b.y,a.y]);E=np.exp
L=np.log
M={
'mm_pow_n':(lambda p,x: p[0]+L(x)-p[2]*L(E(p[1])+x),[2,-0.4,2.8]),
'mm_hill_inh':(lambda p,x: p[0]+L(x)-L(E(p[1])+x)-np.log1p((x/E(p[2]))**p[3]),[1.6,-1.4,-0.1,1.6]),
'mm_inh2':(lambda p,x: p[0]+L(x)-L(E(p[1])+x)-np.log1p((x/E(p[2]))**2),[1.6,-1.4,-0.1]),
'gen_haldane':(lambda p,x: p[0]+L(x)-L(E(p[1])+x+x**p[3]/E(p[2])),[1.5,-1.5,-0.2,2.6]),
'hill_hill_inh':(lambda p,x: p[0]+p[4]*L(x)-L(E(p[1]*p[4])+x**p[4])-np.log1p((x/E(p[2]))**p[3]),[1.6,-1.4,-0.1,1.6,1]),
'mm_inh_pow':(lambda p,x: p[0]+L(x)-L(E(p[1])+x)-p[3]*np.log1p(x/E(p[2])),[1.6,-1.4,-0.1,1.]),
'mm_hillinh_pow':(lambda p,x: p[0]+L(x)-L(E(p[1])+x)-p[4]*np.log1p((x/E(p[2]))**p[3]),[1.6,-1.4,-0.1,1.6,1]),
'mmpow_h':(lambda p,x: p[0]+p[3]*L(x)-p[2]*L(E(p[1])+x),[2,-0.4,2.8,1]),
'haldane_sq':(lambda p,x: p[0]+L(x)-L(E(p[1])+x+x**2/E(p[2])+x**3/E(p[3])),[1.7,-1.3,-0.6,0.9]),
}
out={}
for k,(f,p0) in M.items():
  best=None
  for t in range(60):
    rng=np.random.default_rng(t);p=np.array(p0,float)+(rng.normal(0,0.5,len(p0)) if t else 0)
    try: r=least_squares(lambda p:(f(p,x)-ly)/0.015,p,max_nfev=20000)
    except Exception: continue
    if np.isfinite(r.cost) and (best is None or r.cost<best.cost): best=r
  chi2=2*best.cost;kp=len(p0);J=best.jac
  try: C=np.linalg.pinv(J.T@J)
  except: C=None
  pz=f(best.x,zx)
  # delta method
  eps=1e-6;G=np.array([(f(best.x+eps*np.eye(kp)[i],zx)-pz)/eps for i in range(kp)]).T
  sdl=np.sqrt(np.einsum('ij,jk,ik->i',G,C,G))
  out[k]=dict(chi2=chi2,k=kp,pred=E(pz),sdl=sdl,p=best.x)
  print(f'{k:15s} chi2={chi2:6.2f} k={kp} AIC={chi2+2*kp:6.2f} AICc={chi2+2*kp+2*kp*(kp+1)/(24-kp-1):6.2f} p={np.round(best.x,3)}')
  print('   ',np.round(E(pz),3)); print('  sd%',np.round(100*sdl,1))
np.save('/tmp/e2/re797cb64/s/out.npy',out,allow_pickle=True)
