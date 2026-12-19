import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('../fuente_A.csv');B=pd.read_csv('../fuente_B.csv')
L=np.r_[A.L,B.L].astype(float); z=np.log(np.r_[A.y,B.y]); nA=len(A)
Lx=np.arange(30,151,10.)
w=np.r_[np.full(nA,0.0085),np.full(len(B),0.0043)]
def m2(la,al,lL0,be,m,L): return la+al*np.log(L)-(al-be)/m*np.log1p((L/np.exp(lL0))**m)
for m in [1,1.5,2,2.5,3,4]:
  for fix in [None,(1.7,1.0)]:
    if fix is None:
      f=lambda p: m2(p[0],p[1],p[2],p[3],m,L); p0=[0.9,1.7,4,1.0]
    else:
      f=lambda p: m2(p[0],fix[0],p[1],fix[1],m,L); p0=[0.9,4]
    r=least_squares(lambda p:(f(p)-z)/w,p0)
    pr=r.x
    if fix is None: px=np.exp(m2(pr[0],pr[1],pr[2],pr[3],m,Lx))
    else: px=np.exp(m2(pr[0],fix[0],pr[1],fix[1],m,Lx))
    print(m,fix,np.round(pr,4),'chi2 %.1f'%(2*r.cost),np.round(px,0))
