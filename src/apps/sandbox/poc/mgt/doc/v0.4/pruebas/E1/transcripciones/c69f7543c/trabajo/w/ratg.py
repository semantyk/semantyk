import numpy as np, pandas as pd, sys
from scipy.optimize import least_squares
lo=pd.read_csv('regimen_bajo.csv'); hi=pd.read_csv('regimen_alto.csv'); zx=pd.read_csv('zona_x.csv').x.values
d=pd.concat([lo,hi]); x=d.x.values; y=d.y.values; z=d.z.values
n=int(sys.argv[1]); rng=np.random.default_rng(int(sys.argv[2]))
# second-order sections in log-scale params: num/den factors (1 + 2 zeta s t + s^2 t^2)
def H(p,x):
    s=1j*x; h=np.exp(p[0])*np.ones_like(s)
    for k in range(n):
        tz,zz,tp,zp=p[1+4*k:5+4*k]
        h=h*(1+2*zz*s*np.exp(tz)+(s*np.exp(tz))**2)/(1+2*zp*s*np.exp(tp)+(s*np.exp(tp))**2)
    return h
def unwrap_phase(h):
    # phase continuous from low x: compute via sum of factor phases
    return np.angle(h)
def res(p):
    h=H(p,x)
    return np.r_[(np.log(abs(h))-np.log(y))/0.01,(np.angle(h)-z)/(0.01*abs(z))]
bb=None
for t in range(150):
    p0=[np.log(0.6)]
    for k in range(n): p0+= [rng.uniform(-8,1),rng.uniform(0.05,3),rng.uniform(-8,1),rng.uniform(0.05,3)]
    r=least_squares(res,p0,max_nfev=4000)
    if bb is None or r.cost<bb.cost: bb=r
print('ratSOS',n,'chi2',round(2*bb.cost,1),np.round(bb.x,4))
print(' '.join(f'{v:.4f}' for v in abs(H(bb.x,zx))))
