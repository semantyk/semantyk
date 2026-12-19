import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
La,ya=A.L.values.astype(float),A.y.values;Lb,yb=B.L.values.astype(float),B.y.values
L=np.r_[La,Lb];y=np.r_[ya,yb];s=0.005; Lx=np.arange(30,151,10.)
def gm(p,L,n,be=1.0):
    la,al,lc=p
    l1=la+al*np.log(L); l2=lc+be*np.log(L)
    return -np.logaddexp(-n*l1,-n*l2)/n
for n in [1.5,2,2.5]:
    r=least_squares(lambda p:(gm(p,L,n)-np.log(y))/s,[0.9,1.7,np.log(49)])
    print(n,round(r.cost*2,2),np.exp(r.x[0]),r.x[1],np.exp(r.x[2]),np.round(np.exp(gm(r.x,Lx,n)),1))
r=least_squares(lambda p:(gm(p[:3],L,np.exp(p[3]))-np.log(y))/s,[0.9,1.7,np.log(49),np.log(2)])
print('free n',np.exp(r.x[3]),r.cost*2, r.x)
J=r.jac; cov=np.linalg.inv(J.T@J); print('sd',np.sqrt(np.diag(cov)))
# alpha fixed 1.75 / 1.7 with n=2
for al in [1.7,1.75]:
    r=least_squares(lambda p:(gm([p[0],al,p[1]],L,2)-np.log(y))/s,[0.9,np.log(49)])
    print('al',al,r.cost*2,np.exp(r.x),np.round(np.exp(gm([r.x[0],al,r.x[1]],Lx,2)),1))
# beta free n=2
r=least_squares(lambda p:(gm(p[:3],L,2,p[3])-np.log(y))/s,[0.9,1.7,np.log(49),1.0])
print('be free',r.cost*2,r.x)
