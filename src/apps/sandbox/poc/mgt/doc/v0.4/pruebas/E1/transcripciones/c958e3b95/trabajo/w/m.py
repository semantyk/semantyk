import pandas as pd, numpy as np
from scipy.special import fresnel
from scipy.optimize import least_squares
d=pd.concat([pd.read_csv('regimen_bajo.csv'),pd.read_csv('regimen_alto.csv')])
def model(par,p,x):
    lam,a,x0,A=par[:4]
    s=np.sqrt(2/(lam*p))
    u1=s*(-a/2-(x-x0)); u2=s*(a/2-(x-x0))
    S1,C1=fresnel(u1);S2,C2=fresnel(u2)
    return A*0.5*((C2-C1)**2+(S2-S1)**2)
p=d.p.values;x=d.x.values;y=d.y.values
mx=d.groupby('p').y.transform('max').values
sig=0.01*np.abs(y)+0.003*mx
def res(par): return (model(par,p,x)-y)/sig
r=least_squares(res,[6.67e-4,1.2,0,1],x_scale=[1e-4,0.01,0.01,0.01])
print(r.x, (r.fun**2).sum(), len(y))
for pp in np.unique(p):
    m=p==pp; print(pp, (r.fun[m]**2).mean(), np.linalg.norm(model(r.x,p[m],x[m])-y[m])/np.linalg.norm(y[m]))
np.save('w/par.npy',r.x)
