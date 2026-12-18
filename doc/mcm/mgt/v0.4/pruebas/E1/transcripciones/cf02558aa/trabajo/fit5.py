import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
LA,yA=A.L.values.astype(float),A.y.values;LB,yB=B.L.values.astype(float),B.y.values
LX=np.arange(30,151,10.)
def f(L,a,b,xi,m): return a*L**b*(1+(L/xi)**m)**(-(b-1)/m)
for kfix in [None,1.0]:
 for m in [1,1.25,1.5,1.75,2,2.5,3]:
  def res(q):
    a,b,lxi=q[:3]; k=kfix if kfix else np.exp(q[3])
    return np.r_[np.log(f(LA,a,b,np.exp(lxi),m))-np.log(yA), np.log(k*f(LB,a,b,np.exp(lxi),m))-np.log(yB)]/0.005
  r=least_squares(res,[2,1.75,np.log(60)]+([] if kfix else [0]))
  a,b,lxi=r.x[:3]; k=kfix if kfix else np.exp(r.x[3])
  X=f(LX,a,b,np.exp(lxi),m)
  print('k',kfix,'m',m,'a %.3f b %.4f xi %.1f k %.3f chi2 %.1f'%(a,b,np.exp(lxi),k,np.sum(r.fun**2)),np.round(X[[0,3,6,12]]))
