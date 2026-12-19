import pandas as pd, numpy as np
from scipy.special import fresnel
from scipy.optimize import least_squares
d=pd.concat([pd.read_csv('/tmp/e1/c8ca3bf23/regimen_bajo.csv'),pd.read_csv('/tmp/e1/c8ca3bf23/regimen_alto.csv')])
def I(x,p,a,lam,A,x0):
    s=np.sqrt(2/(lam*p))
    u1=s*(-a-(x-x0)); u2=s*(a-(x-x0))
    S1,C1=fresnel(u1); S2,C2=fresnel(u2)
    return A*0.5*((C2-C1)**2+(S2-S1)**2)
groups=[(p,g.x.values,g.y.values) for p,g in d.groupby('p')]
def res(th,gs=groups):
    a,lam,A,x0=th
    r=[]
    for p,x,y in gs:
        m=I(x,p,a,lam,A,x0)
        sig=0.01*np.abs(m)+0.003*m.max()
        r.append((m-y)/sig)
    return np.concatenate(r)
th0=[0.6,6.64e-4,1.0,0.0]
sol=least_squares(res,th0,x_scale=[0.01,1e-5,0.01,0.01])
print(sol.x, (sol.fun**2).sum(), len(sol.fun))
for p,x,y in groups:
    r=res(sol.x,[(p,x,y)]); print(p, (r**2).mean())
np.save('/tmp/e1/c8ca3bf23/w/th.npy',sol.x)
