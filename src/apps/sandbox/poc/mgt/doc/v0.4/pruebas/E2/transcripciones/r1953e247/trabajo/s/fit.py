import pandas as pd,numpy as np
from scipy.optimize import least_squares
L=pd.read_csv('lento.csv');R=pd.read_csv('rapido.csv')
x=np.r_[L.x,R.x];y=np.r_[L.y,R.y]
Z=pd.read_csv('zona_x.csv',dtype=str).x
xz=Z.astype(float).values
M={
'add':(lambda p,x: p[0]*x+p[1]*x**2,[0.18,0.38]),
'pnorm':(lambda p,x: ((p[0]*x)**p[2]+(p[1]*x**2)**p[2])**(1/p[2]),[0.18,0.38,1]),
'add3':(lambda p,x: p[0]*x+p[1]*x**2+p[2]*x**1.5,[0.18,0.38,0.1]),
'pade':(lambda p,x: x*(p[0]+p[1]*x+p[2]*p[3]*x**2)/(1+p[3]*x),[0.18,1,0.38,1]),
'addpow':(lambda p,x: p[0]*x+p[1]*x**2+p[2]*x**p[3],[0.18,0.38,0.5,1.5]),
}
res={}
for k,(f,p0) in M.items():
  r=least_squares(lambda p: np.log(np.abs(f(p,x)))-np.log(y),p0,max_nfev=20000)
  chi=np.sum((r.fun/0.01)**2)
  print(k,np.round(r.x,4),'chi2=%.1f n=%d'%(chi,len(x)))
  print('  resL',np.round(r.fun[:12]*100,2));print('  resR',np.round(r.fun[12:]*100,2))
  res[k]=f(r.x,xz)
import json
for k in res: print(k,np.round(res[k],4))
