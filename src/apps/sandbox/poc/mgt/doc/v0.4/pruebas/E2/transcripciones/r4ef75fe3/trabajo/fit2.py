import numpy as np,pandas as pd
from scipy.optimize import least_squares
L=pd.read_csv('lento.csv');R=pd.read_csv('rapido.csv');Z=pd.read_csv('zona_x.csv')
x=np.r_[L.x,R.x];y=np.r_[L.y,R.y];zx=Z.x.values
M={
'A_sum':(lambda t,x: t[0]*x+t[1]*x**2,[0.18,0.38]),
'B_3term':(lambda t,x: t[0]*x+t[1]*x**2+t[2]*x**t[3],[0.18,0.38,0.3,1.7]),
'C_blend':(lambda t,x: t[0]*x*(1+(x/t[1])**t[2])**(1/t[2]),[0.18,0.5,0.5]),
'D_blend2':(lambda t,x: t[0]*x*(1+(x/t[1])**t[2])**(t[3]/t[2]),[0.18,0.5,0.5,1.0]),
}
res={}
for k,(f,t0) in M.items():
  best=None
  for sc in [0.5,1,2]:
    tt=np.array(t0,float)*np.r_[1,1,[sc]*(len(t0)-2)] if len(t0)>2 else np.array(t0,float)
    try:
      s=least_squares(lambda t: np.log(np.abs(f(t,x)))-np.log(y),tt,max_nfev=20000)
    except Exception as e: continue
    if best is None or s.cost<best.cost: best=s
  r=best.fun; chi2=np.sum((r/0.01)**2); n=len(x);kp=len(t0)
  pz=f(best.x,zx)
  res[k]=pz
  print(k,np.round(best.x,4),'chi2',round(chi2,1),'dof',n-kp,'AIC',round(chi2+2*kp,1))
  print('  resid lento',np.round(r[:12]*100,1)); print('  resid rap',np.round(r[12:]*100,1))
import json
print(np.round(np.c_[zx,[res[k] for k in res]].T if False else np.c_[zx]+0,4).T)
for k in res: print(k,np.round(res[k],4))
