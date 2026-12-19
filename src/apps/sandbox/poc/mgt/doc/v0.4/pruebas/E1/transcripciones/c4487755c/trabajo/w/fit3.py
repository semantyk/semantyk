import numpy as np,pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('/tmp/e1/c4487755c/fuente_A.csv');B=pd.read_csv('/tmp/e1/c4487755c/fuente_B.csv')
La,ya=A.L.values*1.0,A.y.values;Lb,yb=B.L.values*1.0,B.y.values
def show(name,f,p0,L,y):
  r=lambda p: np.log(f(p,L)/y)
  res=least_squares(r,p0); rr=r(res.x)
  print(name,np.round(res.x,5),'rms %.4f'%np.std(rr), 'chi2/dof %.2f'%(np.sum(rr**2)/0.005**2/(len(L)-len(p0))))
  return res.x
print('A')
show('pow',lambda p,L:p[0]*L**p[1],[2,1.7],La,ya)
show('pow+c/L',lambda p,L:p[0]*L**p[1]*(1+p[2]/L),[2,1.7,0],La,ya)
show('pow+c',lambda p,L:p[0]*L**p[1]+p[2],[2,1.7,0],La,ya)
show('quad',lambda p,L:p[0]*L**2+p[1]*L+p[2],[1,1,0],La,ya)
show('LlogL',lambda p,L:p[0]*L*np.log(p[1]*L),[5,1],La,ya)
show('L2/(1+L/x)',lambda p,L:p[0]*L**2/(1+L/p[1]),[2,20],La,ya)
show('L^2 log',lambda p,L:p[0]*L**2/np.log(p[1]*L),[2,2],La,ya)
print('B')
show('lin',lambda p,L:p[0]*L+p[1],[45,-800],Lb,yb)
show('pow',lambda p,L:p[0]*L**p[1],[40,1],Lb,yb)
show('pow+c',lambda p,L:p[0]*L**p[1]+p[2],[40,1,0],Lb,yb)
show('LlogL',lambda p,L:p[0]*L*np.log(p[1]*L),[5,1],Lb,yb)
show('aL+bLlogL+c',lambda p,L:p[0]*L+p[1]*L*np.log(L)+p[2],[45,0,0],Lb,yb)
