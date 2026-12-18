import numpy as np,pandas as pd
from scipy.optimize import least_squares
L=pd.read_csv('lento.csv');R=pd.read_csv('rapido.csv');Z=pd.read_csv('zona_x.csv')
x=np.r_[L.x,R.x];y=np.r_[L.y,R.y];zx=Z.x.values
def f(t,x):
  a,l1,l2,m=t; x1,x2=np.exp(l1),np.exp(l2)
  return a*x*(1+x/x1)**(m-1)*(1+x/x2)**(2-m)
best=None
for l1 in [-3,-1,1]:
  for l2 in [-1,1,3]:
    for m in [1.3,1.7]:
      s=least_squares(lambda t: np.log(np.abs(f(t,x)))-np.log(y),[0.18,l1,l2,m])
      if best is None or s.cost<best.cost: best=s
print(best.x,'chi2',np.sum((best.fun/0.01)**2))
pB=np.load('pB.npy');pE=f(best.x,zx)
print(np.round((pE/pB-1)*100,2))
np.save('pE.npy',pE)
