import numpy as np,pandas as pd
from scipy.optimize import least_squares
b=pd.read_csv('regimen_bajo.csv');a=pd.read_csv('regimen_alto.csv');zx=pd.read_csv('zona_x.csv').x.values
d=pd.concat([b,a]);x=d.x.values;y=d.y.values;z=d.z.values
def model(p,x,N):
    c=p[0]; f=c+0j
    for k in range(N):
        D=p[1+2*k]; lt=p[2+2*k]
        f=f+D/(1+1j*x*np.exp(lt))
    return f
def res(p,N,mode):
    f=model(p,x,N)
    if mode=='lin': ry=(f.real-y)/(0.01*y)
    else: ry=(np.exp(f.real)-y)/(0.01*y)
    rz=(f.imag-z)/(0.01*np.abs(z))
    return np.r_[ry,rz]
rng=np.random.default_rng(0)
for mode in ['lin','log']:
  for N in [1,2,3]:
    best=None
    for t in range(300):
        p0=np.r_[rng.normal(1,1),np.ravel([[rng.normal(0,2),rng.uniform(-10,3)] for _ in range(N)])]
        try: r=least_squares(res,p0,args=(N,mode))
        except: continue
        if best is None or r.cost<best.cost: best=r
    f=model(best.x,zx,N); yp=f.real if mode=='lin' else np.exp(f.real)
    print(mode,N,'chi2',2*best.cost, 'n',2*len(x), best.x.round(4))
    print(' pred',yp[::4].round(4))
    np.save(f'p_{mode}_{N}.npy',np.c_[zx,yp])
