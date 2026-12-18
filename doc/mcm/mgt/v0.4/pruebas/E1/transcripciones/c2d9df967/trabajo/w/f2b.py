import numpy as np,pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
L=np.r_[A.L.values,B.L.values].astype(float);y=np.r_[A.y.values,B.y.values]
nA=len(A);Z=np.arange(30,151,10.)
F2=lambda L,p,pp,q: p[0]*L**pp*(1+(L/p[1])**q)**(-(pp-1)/q)
for pp,q in [(1.75,1.5),(1.75,1.4),(1.74,1.5),(1.7,2)]:
    r=least_squares(lambda p:(np.log(F2(L,p,pp,q))-np.log(y))/0.005,[2.5,50])
    print(pp,q,np.round(r.x,3),'chi2 %.1f A %.1f'%(np.sum(r.fun**2),np.sum(r.fun[:nA]**2)),np.round(F2(Z,r.x,pp,q)))
# bootstrap F2 free
G=lambda L,p: p[0]*L**p[1]*(1+(L/p[2])**p[3])**(-(p[1]-1)/p[3])
r=least_squares(lambda p:(np.log(G(L,p))-np.log(y))/0.005,[2.5,1.7,50,1.5]);p0=r.x;yf=G(L,p0)
rng=np.random.default_rng(0);P=[]
for i in range(300):
    yy=yf*np.exp(rng.normal(0,0.0065,len(L)))
    rr=least_squares(lambda p:(np.log(G(L,p))-np.log(yy))/0.005,p0)
    P.append(G(Z,rr.x))
P=np.array(P);print('mean',np.round(P.mean(0)));print('sd%',np.round(100*P.std(0)/P.mean(0),2))
