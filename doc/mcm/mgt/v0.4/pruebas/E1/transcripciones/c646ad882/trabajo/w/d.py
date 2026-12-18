import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('../fuente_A.csv');B=pd.read_csv('../fuente_B.csv')
L=np.r_[A.L,B.L].astype(float); z=np.log(np.r_[A.y,B.y]); nA=len(A)
Lx=np.arange(30,151,10.)
def model(p,L,n):
    la,al,lb,be=p
    u=-n*(la+al*np.log(L)); v=-n*(lb+be*np.log(L))
    return -np.logaddexp(u,v)/n
for n in [0.5,1,1.5,2,3,4,6,10,30]:
    r=least_squares(lambda p:(model(p,L,n)-z)/np.r_[np.full(nA,0.0085),np.full(len(B),0.0043)],[0.9,1.7,3.8,1.0])
    chi=2*r.cost
    print(n,np.round(r.x,4),'chi2 %.1f'%chi, np.round(np.exp(model(r.x,Lx,n)),0))
# free n
def res(q):
    return (model(q[:4],L,q[4])-z)/np.r_[np.full(nA,0.0085),np.full(len(B),0.0043)]
r=least_squares(res,[0.9,1.7,3.8,1.0,3],bounds=([-10,0,-10,0,0.1],[10,5,20,5,100]))
print('free',r.x,2*r.cost)
