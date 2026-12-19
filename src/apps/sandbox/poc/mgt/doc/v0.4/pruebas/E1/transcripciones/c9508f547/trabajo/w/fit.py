import numpy as np, pandas as pd
from scipy.optimize import least_squares
d=pd.concat([pd.read_csv('/tmp/e1/c9508f547/regimen_bajo.csv'),pd.read_csv('/tmp/e1/c9508f547/regimen_alto.csv')])
x,y,z=d.x.values,d.y.values,d.z.values
sy=0.01*np.abs(y); sz=0.01*np.abs(z)
zx=pd.read_csv('/tmp/e1/c9508f547/zona_x.csv').x.values
def debye(p,x,n):
    # f = finf + sum D_k/(1+ i x tau_k) ; z = Im with sign s
    finf=p[0]; f=finf+0j
    for k in range(n):
        D=p[1+2*k]; t=np.exp(p[2+2*k]); f=f+D/(1+1j*x*t)
    return f
def magph(p,x,n):
    # H = K prod(1+s/a)/prod(1+s/b) ; numerators n, denominators n
    K=np.exp(p[0]); s=1j*x; H=K+0j
    for k in range(n):
        H*= (1+s/np.exp(p[1+2*k]))/(1+s/np.exp(p[2+2*k]))
    return H
def res_re(p,n,sg):
    f=debye(p,x,n); return np.r_[(f.real-y)/sy,(sg*f.imag-z)/sz]
def res_mp(p,n,sg):
    H=magph(p,x,n); return np.r_[(np.abs(H)-y)/sy,(sg*np.unwrap(np.angle(H))-z)/sz]
rng=np.random.default_rng(0)
for name,res,np_ in [('ReIm',res_re,None),('MagPh',res_mp,None)]:
  for n in [1,2,3]:
    for sg in [1,-1]:
      best=None
      for trial in range(40):
        if name=='ReIm':
            p0=[1.2]+sum([[rng.normal(0,2),rng.uniform(-9,3)] for k in range(n)],[])
        else:
            p0=[np.log(0.6)]+list(rng.uniform(-3,9,2*n))
        try:
            r=least_squares(res,p0,args=(n,sg),max_nfev=800)
        except Exception: continue
        if best is None or r.cost<best.cost: best=r
      print(name,n,sg,'chi2',2*best.cost,'npts',2*len(x),best.x)
      f=(debye if name=='ReIm' else magph)(best.x,zx,n)
      print('  pred', np.round((f.real if name=='ReIm' else np.abs(f))[::4],4))
