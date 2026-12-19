import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
LA=A.L.values.astype(float);yA=A.y.values;LB=B.L.values.astype(float);yB=B.y.values
L=np.r_[LA,LB];y=np.r_[yA,yB];isB=np.r_[np.zeros(len(LA)),np.ones(len(LB))]
X=np.arange(30,151,10.);sig=0.005
def f(p,L):
    a,b,lx,k=p; xi=np.exp(lx)
    return np.log(a)+b*np.log(L)-(b-1)/k*np.log1p((L/xi)**k)
for ls in np.linspace(-0.7,0.4,12):
  bestc=1e9
  for k0 in [0.5,1,2,4,8]:
   for lx0 in [2,3,4,5]:
    s=least_squares(lambda p:(f(p,L)+ls*isB-np.log(y))/sig,[2.5,1.7,lx0,k0],bounds=([1e-3,1.0,0,0.1],[100,3,8,50]),max_nfev=20000)
    if 2*s.cost<bestc: bestc=2*s.cost;bx=s.x
  rA=(f(bx,LA)-np.log(yA))/sig; rB=(f(bx,LB)+ls-np.log(yB))/sig
  print(round(np.exp(-ls),3),'chi2',round(bestc,2),'A',round((rA**2).sum(),1),'B',round((rB**2).sum(),1),np.round(bx,3),np.round(np.exp(f(bx,X))[[0,4,8,12]],0))
print('---resid at s=1')
s=least_squares(lambda p:(f(p,L)-np.log(y))/sig,[2.5,1.7,4,1.5],bounds=([1e-3,1.0,0,0.1],[100,3,8,50]))
print(np.round(s.fun,2))
