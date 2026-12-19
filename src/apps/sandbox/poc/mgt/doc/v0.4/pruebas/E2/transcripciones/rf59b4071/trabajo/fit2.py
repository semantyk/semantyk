import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('instrumento_A.csv');B=pd.read_csv('instrumento_B.csv');Z=pd.read_csv('zona_x.csv')
xa,ra=A.x.values,A.lectura.values; xb,rb=B.x.values,B.lectura.values; xz=Z.x.values
sA=0.013; 
forms={
 'quad': lambda y,k: y*(1+k[0]*y),
 'cubic': lambda y,k: y*(1+k[0]*y+k[1]*y*y),
 'cubiconly': lambda y,k: y*(1+k[0]*y*y),
 'sat': lambda y,k: y/(1+k[0]*y),
 'exp': lambda y,k: np.expm1(k[0]*y)/k[0] if abs(k[0])>1e-12 else y,
 'pow?tanh': lambda y,k: np.tanh(k[0]*y)/k[0],
}
nk={'quad':1,'cubic':2,'cubiconly':1,'sat':1,'exp':1,'pow?tanh':1}
for name,f in forms.items():
  def res(p):
    G,c,al,be=p[:4]; k=p[4:]
    ya=al*xa**be; yb=al*xb**be
    return np.r_[(G*ya+c-ra)/sA, (f(yb,k)-rb)/(0.003*rb)]
  p0=[1,0.8,3,0.62]+[0.001]*nk[name]
  if name=='sat': p0[-1]=-0.001
  s=least_squares(res,p0)
  chi=np.sum(s.fun**2); n=len(s.fun); 
  p=s.x; yz=p[2]*xz**p[3]
  print(name, np.round(p,5), 'chi2/dof',round(chi/(n-len(p)),3), 'chiA',round(np.sum(s.fun[:30]**2),1),'chiB',round(np.sum(s.fun[30:]**2),1))
  print('   yz',np.round(yz,4))
