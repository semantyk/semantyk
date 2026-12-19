import numpy as np, pandas as pd
from scipy.optimize import least_squares
L=pd.read_csv('lento.csv');R=pd.read_csv('rapido.csv')
def fitreg(D,form,p0):
    r=least_squares(lambda p: np.log(form(p,D.x.values))-np.log(D.y.values),p0)
    J=r.jac; cov=np.linalg.inv(J.T@J)*1e-4
    print(r.x, np.sqrt(np.diag(cov)),'chi2',np.sum((r.fun/.01)**2))
    return r.x
# slow: a x (1+ d x^q)
fitreg(L,lambda p,x: p[0]*x*(1+p[1]*x**p[2]),[0.18,1.,0.5])
fitreg(L,lambda p,x: p[0]*x*(1+p[1]*x**0.5),[0.18,1.])
fitreg(L,lambda p,x: p[0]*x*(1+p[1]*x),[0.18,1.])
# fast: b x^2 (1 + c x^-p)
fitreg(R,lambda p,x: p[0]*x**2*(1+p[1]*x**-p[2]),[0.35,1.,0.5])
fitreg(R,lambda p,x: p[0]*x**2*(1+p[1]*x**-0.5),[0.35,1.])
fitreg(R,lambda p,x: p[0]*x**2*(1+p[1]/x),[0.35,1.])
