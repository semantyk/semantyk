import numpy as np,pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('/tmp/e1/cd946dd6a/fuente_A.csv');B=pd.read_csv('/tmp/e1/cd946dd6a/fuente_B.csv')
L=np.r_[A.L.values,B.L.values].astype(float);y=np.r_[A.y.values,B.y.values]
Z=np.arange(30,151,10.)
def g(q,L):
  lb,al,lL0,m=q;x=L/np.exp(lL0)
  return lb+np.log(L)+(al-1)/m*np.log(-np.expm1(-x**m))
def wlc(q,L):
  la,lP,_a,_b=q;x=L/np.exp(lP);return la+np.log(x-1+np.exp(-x))
res=[]
for name,fn,x0 in [('expform',g,[4,1.7,4,1]),('wlc',wlc,[5,3,0,0])]:
  best=None
  for m0 in [0.3,0.7,1,2,3]:
    x=list(x0);x[3]=m0 if name=='expform' else 0
    try:
      r=least_squares(lambda q: fn(q,L)-np.log(y),x)
    except Exception as e: continue
    if best is None or r.cost<best.cost: best=r
  print(name,best.x,np.sum(best.fun**2)/0.005**2,np.round(np.exp(fn(best.x,Z)),1))
  print(' residA',np.round(best.fun[:13]/0.005,1));print(' residB',np.round(best.fun[13:]/0.005,1))
