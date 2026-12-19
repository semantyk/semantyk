import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
La,ya=A.L.values*1.0,A.y.values;Lb,yb=B.L.values*1.0,B.y.values
Lx=np.arange(30,151,10)*1.0
def g(c,d,b,s,L): return ((c*L**d)**(-s)+(b*L)**(-s))**(-1/s)
def cov(r):
  J=r.jac; C=np.linalg.inv(J.T@J); return np.sqrt(np.diag(C))
for s in (2,):
  r=least_squares(lambda q:(g(*q,s,La)-ya)/ya/0.005,[2.45,1.74,49]); print('A only',r.x,cov(r),np.sum(r.fun**2))
  for d in (1.75,):
    r=least_squares(lambda q:(g(q[0],d,q[1],s,La)-ya)/ya/0.005,[2.45,49]); print('A only d',d,r.x,cov(r),np.sum(r.fun**2))
  def res(q): return np.r_[(g(*q[:3],s,La)-ya)/ya/0.005,(q[3]*g(*q[:3],s,Lb)-yb)/yb/0.005]
  r=least_squares(res,[2.45,1.74,49,1]); print('joint k',r.x,cov(r))
  # B only with known asym form: b L (1+(bL/(cL^d))^2)^-1/2
  r=least_squares(lambda q:(g(*q,s,Lb)-yb)/yb/0.005,[2.45,1.74,49]); print('B only',r.x,np.sum(r.fun**2))
# residuals of best joint k=1
def res1(q): return np.r_[(g(*q[:3],2,La)-ya)/ya,(g(*q[:3],2,Lb)-yb)/yb]
r=least_squares(res1,[2.45,1.74,49]); print(np.round(r.fun*100,2))
