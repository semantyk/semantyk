import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
La,ya=A.L.values.astype(float),A.y.values;Lb,yb=B.L.values.astype(float),B.y.values
s=0.005
def gm(p,L,n):
    la,al,lc=p; return -np.logaddexp(-n*(la+al*np.log(L)),-n*(lc+np.log(L)))/n
def res(p): return np.r_[(gm(p[:3],La,2)-np.log(ya))/s,(gm(p[:3],Lb,2)+p[3]-np.log(yb))/s]
r=least_squares(res,[0.9,1.7,np.log(49),0]); J=r.jac;cov=np.linalg.inv(J.T@J)
print(r.cost*2,'k=',np.exp(r.x[3]),'+-',np.sqrt(cov[3,3]))
# jackknife-like: fit A only for alpha, B only for slope -> n=2 prediction
