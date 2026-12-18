import numpy as np,pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('/tmp/e1/cd946dd6a/fuente_A.csv');B=pd.read_csv('/tmp/e1/cd946dd6a/fuente_B.csv')
LA,yA=A.L.values.astype(float),A.y.values;LB,yB=B.L.values.astype(float),B.y.values
# A power fit
p=np.polyfit(np.log(LA),np.log(yA),1);print('A power',p,np.exp(p[1]), 'resid',np.std(np.log(yA)-np.polyval(p,np.log(LA))))
p2=np.polyfit(np.log(LA),np.log(yA),2);print('A quad',p2)
# B fits
for k in [0.3,0.5,0.7,1,1.5,2]:
  X=np.c_[LB,LB**(1-k)];c,res,*_=np.linalg.lstsq(X/yB[:,None],np.ones_like(yB),rcond=None)
  r=X@c/yB-1;print('B k',k,c,np.std(r))
pB=np.polyfit(np.log(LB),np.log(yB),1);print('B power',pB,np.std(np.log(yB)-np.polyval(pB,np.log(LB))))
L=np.concatenate([LA,LB]);y=np.concatenate([yA,yB])
Z=np.arange(30,151,10.)
def f(q,L):
  la,al,lL0,k=q;L0=np.exp(lL0)
  return np.exp(la)+al*np.log(L)+(1-al)/k*np.log1p((L/L0)**k)
for k in [0.5,1,1.5,2,3,4,6]:
  r=least_squares(lambda q: f(list(q)+[k],L)-np.log(y),[1,1.7,np.log(60)])
  q=list(r.x)+[k]
  print(k,np.round(r.x,4),'chi2',np.sum(r.fun**2)/0.005**2, np.round(np.exp(f(q,Z)),1))
r=least_squares(lambda q: f(q,L)-np.log(y),[1,1.7,np.log(60),2],bounds=([-10,1,0,0.1],[10,3,10,20]))
print('free',r.x,np.sum(r.fun**2)/0.005**2,np.round(np.exp(f(r.x,Z)),1))
