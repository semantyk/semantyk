import pandas as pd,numpy as np
from scipy.optimize import least_squares
L=pd.read_csv('lento.csv');R=pd.read_csv('rapido.csv')
for nm,D,f,p0 in [('lento',L,lambda p,x:p[0]*x+p[1]*x**p[2],[0.18,1,2]),('rapido',R,lambda p,x:p[0]*x**2+p[1]*x**p[2],[0.38,1,1])]:
  x,y=D.x.values,D.y.values
  r=least_squares(lambda p: np.log(np.abs(f(p,x)))-np.log(y),p0)
  J=r.jac;cov=np.linalg.inv(J.T@J)*0.01**2
  print(nm,r.x,np.sqrt(np.diag(cov)),'chi2',np.sum((r.fun/.01)**2))
  # fixed exponent fits
  for e in ([2,1.5,1.7] if nm=='lento' else [1,1.5,1.7]):
    g=lambda p,x:(p[0]*x+p[1]*x**e) if nm=='lento' else (p[0]*x**2+p[1]*x**e)
    r=least_squares(lambda p: np.log(np.abs(g(p,x)))-np.log(y),p0[:2])
    print('  e=',e,r.x,'chi2',np.sum((r.fun/.01)**2))
  # pure power
  c=np.polyfit(np.log(x),np.log(y),1);print('  pure power slope',c[0])
