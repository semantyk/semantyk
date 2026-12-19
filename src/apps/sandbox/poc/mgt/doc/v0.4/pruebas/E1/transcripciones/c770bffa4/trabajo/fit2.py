import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
La,ya=A.L.values.astype(float),A.y.values;Lb,yb=B.L.values.astype(float),B.y.values
L=np.r_[La,Lb];y=np.r_[ya,yb];s=0.005
def model(p,L):
    la,al,lxi,lm,be=p; m=np.exp(lm); xi=np.exp(lxi)
    return la+al*np.log(L)+(be-al)/m*np.log1p((L/xi)**m)
def res(p): return (model(p,L)-np.log(y))/s
best=None
for m0 in [0.5,1,2,4,8]:
  for be0 in [1.0]:
    r=least_squares(res,[np.log(2.55),1.7,np.log(67),np.log(m0),be0])
    print(m0, r.cost*2, r.x, np.exp(r.x[2]),np.exp(r.x[3]))
    if best is None or r.cost<best.cost: best=r
Lx=np.arange(30,151,10.)
print(np.exp(model(best.x,Lx)))
# fixed beta=1
def res1(p): return res(np.r_[p,1.0])
for m0 in [0.5,1,2,4,8]:
    r=least_squares(res1,[np.log(2.55),1.7,np.log(67),np.log(m0)])
    print('b1',m0, r.cost*2, r.x, np.exp(r.x[2]),np.exp(r.x[3]))
    print(np.round(np.exp(model(np.r_[r.x,1],Lx)),1))
print('chi2 A pure power', )
