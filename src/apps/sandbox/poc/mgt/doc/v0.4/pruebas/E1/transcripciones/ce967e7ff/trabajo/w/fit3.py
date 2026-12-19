import numpy as np, pandas as pd
from scipy.optimize import least_squares
d=pd.concat([pd.read_csv('/tmp/e1/ce967e7ff/regimen_bajo.csv'),pd.read_csv('/tmp/e1/ce967e7ff/regimen_alto.csv')])
x,y,z=d.x.values,d.y.values,d.z.values
zx=pd.read_csv('/tmp/e1/ce967e7ff/zona_x.csv').x.values
def H(p,x,m,n):
    s=1j*x
    N=1+sum(p[1+k]*s**(k+1) for k in range(m))
    D=1+sum(p[1+m+k]*s**(k+1) for k in range(n))
    return np.exp(p[0])*N/D
def res(p,m,n):
    h=H(p,x,m,n)
    return np.r_[(np.abs(h)-y)/(0.01*y),(np.angle(h)-z)/(0.01*np.abs(z))]
rng=np.random.default_rng(2)
for m,n in [(2,2),(3,3),(1,1),(2,3),(3,2)]:
    bb=None
    for t in range(60):
        p0=np.r_[np.log(0.6),[rng.choice([-1,1])*np.exp(rng.uniform(-8,1)*(k+1)/1.5) for k in range(m)],[np.exp(rng.uniform(-8,1)*(k+1)/1.5) for k in range(n)]]
        try: r=least_squares(res,p0,args=(m,n),max_nfev=400,x_scale='jac')
        except Exception: continue
        if bb is None or r.cost<bb.cost: bb=r
    chi=2*bb.cost/(160-len(bb.x))
    print(m,n,round(chi,3),bb.x)
    print(' Nroots',np.roots(np.r_[bb.x[1:1+m][::-1],1]),'Droots',np.roots(np.r_[bb.x[1+m:][::-1],1]))
    print(' pred',np.round(np.abs(H(bb.x,zx,m,n)),4))
