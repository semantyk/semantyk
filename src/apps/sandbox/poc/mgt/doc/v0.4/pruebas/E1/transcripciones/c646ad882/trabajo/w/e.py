import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('../fuente_A.csv');B=pd.read_csv('../fuente_B.csv')
L=np.r_[A.L,B.L].astype(float); z=np.log(np.r_[A.y,B.y]); nA=len(A)
Lx=np.arange(30,151,10.)
def model(p,L,n):
    la,al,lb,be=p
    return -np.logaddexp(-n*(la+al*np.log(L)),-n*(lb+be*np.log(L)))/n
w=np.r_[np.full(nA,0.0085),np.full(len(B),0.0043)]
for n in [1,2,3,5]:
  for lk in np.linspace(-0.6,0.6,7):
    def res(p):
        m=model(p,L,n); m[nA:]+=lk
        return (m-z)/w
    r=least_squares(res,[0.9,1.7,3.8,1.0])
    print(n,'k=%.2f'%np.exp(lk),'chi2 %.1f'%(2*r.cost),np.round(r.x,3))
