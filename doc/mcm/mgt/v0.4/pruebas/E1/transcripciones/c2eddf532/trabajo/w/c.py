import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
La,ya=A.L.values*1.0,A.y.values;Lb,yb=B.L.values*1.0,B.y.values
Lx=np.arange(30,151,10)*1.0
def f(p,L):
  c,d,xi,pp=p[:4]
  return c*L**d/(1+(L/xi)**pp)**((d-1)/pp)
def f2(p,L): # asymptote exponent free
  c,d,xi,pp,e=p[:5]
  return c*L**d/(1+(L/xi)**pp)**((d-e)/pp)
for fixk in (True,False):
 for pp in (0.5,1,2,3,None):
  def res(q):
    if pp is None: p=q[:4]; k=1 if fixk else q[4]
    else: p=list(q[:3])+[pp]; k=1 if fixk else q[3]
    return np.r_[(f(p,La)-ya)/ya/0.005,(k*f(p,Lb)-yb)/yb/0.005]
  p0=[2.5,1.7,68]+([] if pp else [1])+([] if fixk else [1])
  r=least_squares(res,p0,max_nfev=50000)
  q=r.x; p=list(q[:3])+[pp if pp else q[3]]
  print('fixk',fixk,'p',pp,np.round(q,4),'chi2 %.1f'%np.sum(r.fun**2),'chiA %.1f chiB %.1f'%(np.sum(r.fun[:13]**2),np.sum(r.fun[13:]**2)))
  print('   ',np.round(f(p,Lx),1))
