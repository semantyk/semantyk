import numpy as np,pandas as pd
from scipy.optimize import least_squares
from scipy.integrate import quad
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
L=np.r_[A.L.values,B.L.values].astype(float);y=np.r_[A.y.values,B.y.values]
Z=np.arange(30,151,10.)
nA=len(A)
def rep(name,f,p0,bounds=(-np.inf,np.inf)):
    r=least_squares(lambda p: (np.log(f(L,p))-np.log(y))/0.005,p0,bounds=bounds,max_nfev=20000)
    res=r.fun
    J=r.jac; 
    try: cov=np.linalg.inv(J.T@J); se=np.sqrt(np.diag(cov))
    except: se=None
    print(name,'p',np.round(r.x,4),'se',None if se is None else np.round(se,4))
    print('  chi2 A',round(np.sum(res[:nA]**2),1),'B',round(np.sum(res[nA:]**2),1))
    print('  Z',np.round(f(Z,r.x),1))
    return r.x
# kink: power until Ls then tangent line
def kink(L,p):
    a,pp,Ls=p
    return np.where(L<Ls,a*L**pp,a*Ls**pp+a*pp*Ls**(pp-1)*(L-Ls))
rep('kink',kink,[2.5,1.7,32])
# soft-min derivative integrated
from functools import lru_cache
def soft(L,p):
    a,pp,s,n=p
    d=lambda l: ((a*pp*l**(pp-1))**(-n)+s**(-n))**(-1/n)
    out=[]
    for x in L:
        out.append(quad(d,0,x,limit=200,points=[30] if x>30 else None)[0])
    return np.array(out)
rep('softderiv',soft,[2.5,1.7,49,5],bounds=([0.1,1.1,10,0.3],[20,3,200,200]))
# F2 crossover
F2=lambda L,p: p[0]*L**p[1]*(1+(L/p[2])**p[3])**(-(p[1]-1)/p[3])
rep('F2',F2,[2.5,1.7,40,3],bounds=([0.1,1.1,1,0.1],[20,3,1000,100]))
# F2 + const
F2c=lambda L,p: p[0]*L**p[1]*(1+(L/p[2])**p[3])**(-(p[1]-1)/p[3])+p[4]
rep('F2c',F2c,[2.5,1.7,40,3,0],bounds=([0.1,1.1,1,0.1,-2000],[20,3,1000,100,2000]))
# WLC generalized
W=lambda L,p: p[0]*(L-p[1]*(1-np.exp(-(L/p[1]))))
rep('WLC',W,[49,13])
