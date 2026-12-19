import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
L=np.r_[A.L,B.L].astype(float);y=np.r_[A.y,B.y]
X=np.arange(30,151,10.)
s=0.005
def M1(p,L):
    la,al,lx,k=p; a=np.exp(la);xi=np.exp(lx)
    return np.log(a)+al*np.log(L)-(al-1)/k*np.log1p((L/xi)**k)
res=lambda p: (M1(p,L)-np.log(y))/s
best=None
for al0 in [1.5,1.7,1.9,2]:
  for lx0 in np.log([10,30,60,100]):
    for k0 in [0.5,1,2,4]:
      r=least_squares(res,[0.8,al0,lx0,k0],bounds=([-10,1,-5,0.05],[10,3,10,30]))
      if best is None or r.cost<best.cost: best=r
p=best.x;print('M1',p,'chi2',2*best.cost,'xi',np.exp(p[2]))
print(np.round(np.exp(M1(p,X)),1))
rA=(np.exp(M1(p,A.L.values))/A.y-1)*100;rB=(np.exp(M1(p,B.L.values))/B.y-1)*100
print(np.round(rA,2));print(np.round(rB,2))
# B-only fits
LB=B.L.values.astype(float);yB=B.y.values
for name,f,p0 in [('bL+c',lambda p,L:p[0]*L+p[1],[44,0]),('aL^p',lambda p,L:p[0]*L**p[1],[40,1]),
  ('b L - d L^0.3',lambda p,L:p[0]*L-p[1]*L**0.3,[45,1]),('bL+cLlnL',lambda p,L:p[0]*L+p[1]*L*np.log(L),[40,1])]:
    r=least_squares(lambda p:(f(p,LB)/yB-1)/s,p0);print(name,r.x,'chi2',2*r.cost)
