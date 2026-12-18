import pandas as pd, numpy as np
from scipy.special import fresnel
from scipy.optimize import least_squares
d=pd.concat([pd.read_csv('/tmp/e1/c995bf8e4/regimen_bajo.csv'),pd.read_csv('/tmp/e1/c995bf8e4/regimen_alto.csv')])
def model(par,p,x):
    a,lc,I0,al,x0=par
    L=np.exp(lc)*p**al
    s=np.sqrt(2/L)
    v1=s*(-a/2-(x-x0)); v2=s*(a/2-(x-x0))
    S1,C1=fresnel(v1); S2,C2=fresnel(v2)
    return I0*0.5*((C2-C1)**2+(S2-S1)**2)
P=d.p.values;X=d.x.values;Y=d.y.values
mx=d.groupby('p').y.transform('max').values
def res(par,mask=slice(None)):
    m=model(par,P,X)
    sig=0.01*np.abs(m)+0.003*mx
    return ((m-Y)/sig)[mask]
r=least_squares(res,[1.2,np.log(6.7e-4),1,1,0])
print(r.x, np.exp(r.x[1]), 'chi2/n',np.mean(r.fun**2))
for p in np.unique(P):
    k=P==p; m=model(r.x,P[k],X[k])
    print(p, np.linalg.norm(m-Y[k])/np.linalg.norm(Y[k]), np.mean(r.fun[k]**2))
np.save('/tmp/e1/c995bf8e4/w/par.npy',r.x)
