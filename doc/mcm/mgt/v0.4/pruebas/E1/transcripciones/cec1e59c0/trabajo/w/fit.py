import numpy as np, pandas as pd
from scipy.optimize import least_squares
b=pd.read_csv('/tmp/e1/cec1e59c0/regimen_bajo.csv');a=pd.read_csv('/tmp/e1/cec1e59c0/regimen_alto.csv')
d=pd.concat([b,a]);X=d.x.values;Y=d.y.values;Z=d.z.values
zx=pd.read_csv('/tmp/e1/cec1e59c0/zona_x.csv').x.values
def debye(p,x,K):
    einf=p[0]; f=np.full(len(x),einf,complex)
    for k in range(K):
        D=p[1+2*k]; lt=p[2+2*k]; f=f+D/(1+1j*x*np.exp(lt))
    return f
def res(p,K):
    f=debye(p,X,K); return np.r_[(f.real-Y)/Y,(f.imag-Z)/np.abs(Z)]/0.01
rng=np.random.default_rng(0)
for K in [2,3,4]:
    best=None
    for t in range(300):
        p0=np.r_[1.2,np.ravel([[rng.normal(0,3),rng.uniform(-9,3)] for k in range(K)])]
        try: r=least_squares(res,p0,args=(K,),method='lm',max_nfev=4000)
        except Exception: continue
        if best is None or r.cost<best[0].cost-1e-9: best=(r,)
        sols=None
    r=best[0]; chi=2*r.cost
    print(K,'chi2',chi,'n',160,'p',r.x)
    sols=[]
    # collect all good sols
