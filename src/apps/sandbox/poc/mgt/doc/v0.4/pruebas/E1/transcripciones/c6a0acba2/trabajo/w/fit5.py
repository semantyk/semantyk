import numpy as np, pandas as pd
from scipy.optimize import least_squares
lo=pd.read_csv('regimen_bajo.csv'); hi=pd.read_csv('regimen_alto.csv'); d=pd.concat([lo,hi])
x=d.x.values; y=d.y.values; z=d.z.values
xz=pd.read_csv('zona_x.csv').x.values
def H(p,x):
    K,a1,a2,b1,b2=p; s=1j*x
    return np.exp(K)*(1+s*np.exp(a1))*(1+s*np.exp(a2))/((1+s*np.exp(b1))*(1+s*np.exp(b2)))
def res(p):
    h=H(p,x); return np.concatenate([(np.abs(h)-y)/(0.01*y),(np.angle(h)-z)/(0.01*np.abs(z))])
best=None; rng=np.random.default_rng(3)
for k in range(300):
    p0=np.concatenate([[np.log(0.6)],rng.uniform(-8,1,4)])
    r=least_squares(res,p0)
    if best is None or r.cost<best.cost: best=r
p=best.x; print('real zeros chi2/n',2*best.cost/160,'zeros',1/np.exp(p[1:3]),'poles',1/np.exp(p[3:]))
print(np.round(np.abs(H(p,xz)),3))
# residual check for ap2 model
