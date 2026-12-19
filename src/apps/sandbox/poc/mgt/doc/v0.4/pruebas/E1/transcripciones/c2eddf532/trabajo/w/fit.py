import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
La,ya=A.L.values*1.0,A.y.values;Lb,yb=B.L.values*1.0,B.y.values
Lx=np.arange(30,151,10)*1.0
models={
 'cross1':(lambda p,L: p[0]*L**2/(1+L/p[1]), [2,16]),
 'crossp':(lambda p,L: p[0]*L**2/(1+(L/p[1])**p[2])**(1/p[2]), [2,16,1]),
 'cross1c':(lambda p,L: p[0]*L**2/(1+L/p[1])+p[2]*L, [2,16,0]),
 'cross1d':(lambda p,L: p[0]*L**2/(1+L/p[1])+p[2], [2,16,0]),
 'cross_exp':(lambda p,L: p[0]*L*p[1]*(1-np.exp(-L/p[1]))+p[2]*L, [2,16,0]),
 'pow_cross':(lambda p,L: p[0]*L**p[2]/(1+L/p[1])**(p[2]-1), [2,16,2]),
 'pow_crossq':(lambda p,L: p[0]*L**p[2]/(1+L/p[1])**(p[3]), [2,16,2,1]),
}
for name,(f,p0) in models.items():
  def res(q):
    p=q[:-1];k=q[-1]
    return np.r_[(f(p,La)-ya)/ya/0.005,(k*f(p,Lb)-yb)/yb/0.005]
  r=least_squares(res,p0+[1.4],max_nfev=20000)
  chi=np.sum(r.fun**2);n=len(r.fun);
  print(name,np.round(r.x,4),'chi2=%.1f dof=%d'%(chi,n-len(r.x)))
  print('  ',np.round(f(r.x[:-1],Lx),1))
