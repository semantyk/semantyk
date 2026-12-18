import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
La,ya=A.L.values*1.0,A.y.values;Lb,yb=B.L.values*1.0,B.y.values
Lx=np.arange(30,151,10)*1.0
def g(c,d,b,s,L): return ((c*L**d)**(-s)+(b*L)**(-s))**(-1/s)
for s in (1,1.5,2,2.5,3,None):
 for fixk in (True,False):
  def res(q):
    c,d,b=q[:3]; ss=s if s else q[3]; k=1 if fixk else q[-1]
    return np.r_[(g(c,d,b,ss,La)-ya)/ya/0.005,(k*g(c,d,b,ss,Lb)-yb)/yb/0.005]
  p0=[2.5,1.7,49]+([] if s else [2])+([] if fixk else [1])
  r=least_squares(res,p0,max_nfev=50000); q=r.x
  ss=s if s else q[3]
  print('s',s,'fixk',fixk,np.round(q,4),'chi2 %.2f'%np.sum(r.fun**2))
  print('   ',np.round(g(*q[:3],ss,Lx),1))
