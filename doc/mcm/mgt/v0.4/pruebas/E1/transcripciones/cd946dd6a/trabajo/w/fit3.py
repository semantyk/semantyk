import numpy as np,pandas as pd
from scipy.optimize import least_squares
from scipy.integrate import cumulative_trapezoid
A=pd.read_csv('/tmp/e1/cd946dd6a/fuente_A.csv');B=pd.read_csv('/tmp/e1/cd946dd6a/fuente_B.csv')
L=np.r_[A.L.values,B.L.values].astype(float);y=np.r_[A.y.values,B.y.values]
Z=np.arange(30,151,10.)
def f(q,L):
  la,al,lL0,k=q;L0=np.exp(lL0)
  return la+al*np.log(L)+(1-al)/k*np.log1p((L/L0)**k)
r=least_squares(lambda q: f(q,L)-np.log(y),[1,1.7,4,1.5]);print(r.x,np.round(r.fun/0.005,1))
# 5-param local exponent model
grid=np.exp(np.linspace(np.log(1),np.log(3000),4000))
def h(q,LL):
  c,al,lL0,k,p=q; s=1+(al-1)/(1+(grid/np.exp(lL0))**k)**p
  I=cumulative_trapezoid(s/grid,grid,initial=0)
  return c+np.interp(np.log(LL),np.log(grid),I)
best=None
for k0 in [0.7,1.5,3]:
 for p0 in [0.5,1,2]:
  try: rr=least_squares(lambda q: h(q,L)-np.log(y),[1,1.7,4,k0,p0],bounds=([-10,1,0,0.05,0.05],[10,3,8,20,20]))
  except Exception: continue
  if best is None or rr.cost<best.cost: best=rr
print('5p',best.x,np.sum(best.fun**2)/0.005**2,np.round(np.exp(h(best.x,Z)),1))
print(np.round(np.exp(f(r.x,Z)),1))
