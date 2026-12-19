import numpy as np,pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
la,ya=A.L.values.astype(float),A.y.values;lb,yb=B.L.values.astype(float),B.y.values
Z=np.arange(30,151,10.)
def model(L,a,al,xi,n,be=1.0):
    return a*L**al*(1+(L/xi)**n)**((be-al)/n)
def run(n=None,be=1.0,free_be=False):
    def res(p):
        la_,al,lxi,lk=p[:4]
        nn=n if n is not None else np.exp(p[4])
        b=p[-1] if free_be else be
        ma=model(la,np.exp(la_),al,np.exp(lxi),nn,b)
        mb=np.exp(lk)*model(lb,np.exp(la_),al,np.exp(lxi),nn,b)
        return np.r_[np.log(ya/ma),np.log(yb/mb)]/0.005
    p0=[1,1.7,np.log(30),0]+([0] if n is None else [])+([1] if free_be else [])
    r=least_squares(res,p0)
    J=r.jac;cov=np.linalg.pinv(J.T@J)
    p=r.x;nn=n if n is not None else np.exp(p[4]);b=p[-1] if free_be else be
    pred=model(Z,np.exp(p[0]),p[1],np.exp(p[2]),nn,b)
    print(f'n={n} be={b:.3f} chi2={2*r.cost:.1f} a={np.exp(p[0]):.3f} al={p[1]:.3f} xi={np.exp(p[2]):.2f}+-{np.exp(p[2])*np.sqrt(cov[2,2]):.2f} k={np.exp(p[3]):.3f} nn={nn:.2f}')
    print(np.round(pred,1))
    return pred
for n in [0.5,1,2,4]: run(n)
run(None)
run(1,free_be=True)
