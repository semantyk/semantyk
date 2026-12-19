import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
La,ya=A.L.values.astype(float),A.y.values;Lb,yb=B.L.values.astype(float),B.y.values
s=0.005; Lx=np.arange(30,151,10.)
def model(p,L):
    la,al,lxi,lm,be=p[:5]; m=np.exp(lm); xi=np.exp(lxi)
    return la+al*np.log(L)+(be-al)/m*np.log1p((L/xi)**m)
def res(p,fixbe=None):
    q=list(p[:4])+[fixbe if fixbe is not None else p[4]]; lk=p[-1]
    return np.r_[(model(q,La)-np.log(ya))/s,(model(q,Lb)+lk-np.log(yb))/s]
for fb in [None,1.0]:
  for m0 in [0.5,1,2,4]:
    for lk0 in [-1,0,1]:
      p0=[np.log(2.55),1.7,np.log(67),np.log(m0)]+([1.0] if fb is None else [])+[lk0]
      r=least_squares(lambda p:res(p,fb),p0)
      q=list(r.x[:4])+[fb if fb is not None else r.x[4]]
      print(fb,m0,lk0,round(r.cost*2,2),'k=%.3f xi=%.1f m=%.2f'%(np.exp(r.x[-1]),np.exp(r.x[2]),np.exp(r.x[3])), np.round(np.exp(model(q,Lx[[0,4,8,12]])),0))
