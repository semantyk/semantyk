import numpy as np, pandas as pd
from scipy.optimize import least_squares
lo=pd.read_csv('regimen_bajo.csv'); hi=pd.read_csv('regimen_alto.csv'); d=pd.concat([lo,hi])
x=d.x.values;y=d.y.values;z=d.z.values
def debye(p,x):
    c=p[0]; f=c+0j
    for i in range(1,len(p),2):
        a=p[i]; lt=p[i+1]
        f=f+a/(1+1j*x*np.exp(lt))
    return f
def res(p):
    f=debye(p,x); return np.r_[(f.real-y)/np.abs(y),(f.imag-z)/np.abs(z)]
best=None
for s in range(200):
    rng=np.random.default_rng(s)
    p0=[1.2,0.3,rng.uniform(-6,2),-0.6,rng.uniform(-8,0)]
    r=least_squares(res,p0)
    if best is None or r.cost<best.cost: best=r
print(best.x, best.cost*2/160, np.sqrt(best.cost*2/160))
np.save('w/p2.npy',best.x)
