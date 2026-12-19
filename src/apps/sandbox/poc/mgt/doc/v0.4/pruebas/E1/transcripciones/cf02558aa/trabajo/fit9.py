import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
LA,yA=A.L.values.astype(float),A.y.values;LB,yB=B.L.values.astype(float),B.y.values
LX=np.arange(30,151,10.)
def f(L,a,b,xi,m): return a*L**b*(1+(L/xi)**m)**(-(b-1)/m)
for m in [1,2,None]:
 for mode in ['k','off','k+off','Lshift','pow']:
  def unpack(q):
    a,b,lxi=q[:3]; i=3
    mm=m
    if m is None: mm=q[i]; i+=1
    return a,b,np.exp(lxi),mm,q[i:]
  def res(q):
    a,b,xi,mm,e=unpack(q)
    yb=f(LB,a,b,xi,mm)
    if mode=='k': yb=np.exp(e[0])*yb
    if mode=='off': yb=yb+e[0]*1000
    if mode=='k+off': yb=np.exp(e[0])*yb+e[1]*1000
    if mode=='Lshift': yb=f(LB+e[0]*100,a,b,xi,mm)
    if mode=='pow': yb=np.exp(e[0])*yb**(1+e[1])
    return np.r_[np.log(f(LA,a,b,xi,mm))-np.log(yA), np.log(np.abs(yb))-np.log(yB)]/0.005
  ne={'k':1,'off':1,'k+off':2,'Lshift':1,'pow':2}[mode]
  p0=[2.1,1.74,np.log(60)]+([1.5] if m is None else [])+[0]*ne
  try:
   r=least_squares(res,p0)
   a,b,xi,mm,e=unpack(r.x)
   print(m,mode,'a %.3f b %.4f xi %.1f m %.2f'%(a,b,xi,mm),np.round(e,4),'chi2 %.1f'%np.sum(r.fun**2),np.round(f(LX,a,b,xi,mm)[[0,3,6,12]]))
  except Exception as ex: print(m,mode,ex)
