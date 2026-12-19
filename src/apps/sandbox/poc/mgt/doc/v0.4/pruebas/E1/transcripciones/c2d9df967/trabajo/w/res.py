import numpy as np,pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
L=np.r_[A.L.values,B.L.values].astype(float);y=np.r_[A.y.values,B.y.values]
nA=len(A);Z=np.arange(30,151,10.)
def go(name,f,p0,bounds=(-np.inf,np.inf),w=None):
    r=least_squares(lambda p: (np.log(f(L,p))-np.log(y))/0.005,p0,bounds=bounds,max_nfev=50000)
    print(name,np.round(r.x,4),'chi2',round(np.sum(r.fun**2),1),'A',round(np.sum(r.fun[:nA]**2),1))
    print('  resA',np.round(r.fun[:nA],1));print('  resB',np.round(r.fun[nA:],1))
    print('  Z',np.round(f(Z,r.x),1))
    return r
kink=lambda L,p: np.where(L<p[2],p[0]*L**p[1],p[0]*p[2]**p[1]+p[0]*p[1]*p[2]**(p[1]-1)*(L-p[2]))
go('kink',kink,[2.5,1.7,32])
F2=lambda L,p: p[0]*L**p[1]*(1+(L/p[2])**p[3])**(-(p[1]-1)/p[3])
go('F2',F2,[2.5,1.7,40,3],bounds=([0.1,1.1,1,0.1],[20,3,1000,100]))
for pf in [1.75,5/3,1.7]:
  F2f=lambda L,p,pf=pf: p[0]*L**pf*(1+(L/p[1])**p[2])**(-(pf-1)/p[2])
  go('F2 p=%.4f'%pf,F2f,[2.5,40,3],bounds=([0.1,1,0.1],[20,1000,100]))
# F2 with B scale
F2s=lambda L,p: p[0]*L**p[1]*(1+(L/p[2])**p[3])**(-(p[1]-1)/p[3])*np.where(L>300,p[4],1)
go('F2 Bscale',F2s,[2.5,1.7,40,3,1],bounds=([0.1,1.1,1,0.1,0.2],[20,3,1000,100,5]))
