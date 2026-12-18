import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
La,ya=A.L.values*1.0,A.y.values;Lb,yb=B.L.values*1.0,B.y.values
def fit(f,p0,L,y):
  r=least_squares(lambda p:(f(p,L)-y)/y/0.005,p0,max_nfev=20000)
  return r.x,np.sum(r.fun**2),len(L)-len(p0)
ms={'pow':(lambda p,L:p[0]*L**p[1],[2,1.7]),
'pow+c':(lambda p,L:p[0]*L**p[1]+p[2],[2,1.7,0]),
'pow+lin':(lambda p,L:p[0]*L**p[1]+p[2]*L,[2,1.7,0]),
'quad':(lambda p,L:p[0]*L**2+p[1]*L+p[2],[1,1,0]),
'LlnL':(lambda p,L:p[0]*L*np.log(L)+p[1]*L+p[2],[1,1,0]),
'lin':(lambda p,L:p[0]*L+p[1],[50,0]),
'lin+inv':(lambda p,L:p[0]*L+p[1]+p[2]/L,[50,0,0]),
'L^2/(L+x)':(lambda p,L:p[0]*L**2/(L+p[1]),[50,15]),
}
for nm,(f,p0) in ms.items():
  for tag,L,y in (('A',La,ya),('B',Lb,yb)):
    try:
      x,c,d=fit(f,p0,L,y);print(nm,tag,np.round(x,4),'chi2 %.1f dof %d'%(c,d))
    except Exception as e: print(nm,tag,e)
