import numpy as np,pandas as pd
from scipy.optimize import least_squares
B=pd.read_csv('fuente_B.csv');L=B.L.values.astype(float);y=B.y.values
for r0 in [None,0.5,1,1.5,2,3]:
    if r0 is None:
        f=lambda p: (np.log(p[0]*L*(1-p[1]*L**(-p[2])))-np.log(y))/0.005; p0=[50,13,1]
    else:
        f=lambda p,r0=r0: (np.log(p[0]*L*(1-p[1]*L**(-r0)))-np.log(y))/0.005; p0=[50,13*400**(r0-1)*0.0+13**r0]
    rr=least_squares(f,p0,max_nfev=20000)
    J=rr.jac;se=np.sqrt(np.diag(np.linalg.inv(J.T@J)))
    print(r0,np.round(rr.x,4),np.round(se,4),'chi2',round(np.sum(rr.fun**2),2))
