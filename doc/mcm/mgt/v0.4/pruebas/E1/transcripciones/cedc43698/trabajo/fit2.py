import numpy as np,pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
la,ya=A.L.values.astype(float),A.y.values;lb,yb=B.L.values.astype(float),B.y.values
Z=np.arange(30,151,10.)
def model(L,a,al,xi,n,be=1.0):
    return a*L**al*(1+(L/xi)**n)**((be-al)/n)
def res(p,kfix=None,nfix=None):
    a,al,lxi=np.exp(p[0]),p[1],np.exp(p[2])
    i=3
    if kfix is None: k=np.exp(p[i]);i+=1
    else: k=kfix
    if nfix is None: n=np.exp(p[i])
    else: n=nfix
    ma=model(la,a,al,lxi,n);mb=k*model(lb,a,al,lxi,n)
    return np.r_[np.log(ya/ma)/0.0085,np.log(yb/mb)/0.005]
def go(kfix=None,nfix=None):
    p0=[1,1.7,np.log(60)]+([0] if kfix is None else [])+([0.3] if nfix is None else [])
    r=least_squares(lambda p:res(p,kfix,nfix),p0)
    J=r.jac;cov=np.linalg.pinv(J.T@J);se=np.sqrt(np.diag(cov))
    print(kfix,nfix,'chi2',round(2*r.cost,1),np.round(r.x,3),np.round(se,3))
    p=r.x;i=3
    k=np.exp(p[i]) if kfix is None else kfix; i+= (kfix is None)
    n=np.exp(p[i]) if nfix is None else nfix
    pred=model(Z,np.exp(p[0]),p[1],np.exp(p[2]),n)
    # MC param uncertainty
    rng=np.random.default_rng(0);S=rng.multivariate_normal(p,cov,2000)
    P=[]
    for s in S:
        i=3;nn=np.exp(s[i+(kfix is None)]) if nfix is None else nfix
        P.append(model(Z,np.exp(s[0]),s[1],np.exp(s[2]),nn))
    P=np.array(P);print(np.round(pred,0));print(np.round(np.std(P,0)/pred*100,1))
    return pred
go();go(kfix=1.0)
for n in [1,1.5,2,3]: go(kfix=1.0,nfix=n)
