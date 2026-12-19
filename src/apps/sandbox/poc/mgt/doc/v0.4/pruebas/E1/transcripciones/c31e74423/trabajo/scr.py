import os
os.environ['OMP_NUM_THREADS']='1'
import numpy as np, sys, time
from opt2 import *
from scipy.optimize import minimize
def soft2(z, s, mu, it):
    def f(w):
        E, g, gs = energy(w[:-1], w[-1])
        return w[-1] + mu*E, np.concatenate([mu*g, [1 + mu*gs]])
    r = minimize(f, np.concatenate([z, [s]]), jac=True, method='L-BFGS-B', options={'maxiter': it, 'ftol': 1e-14, 'gtol': 1e-9})
    return r.x[:-1], r.x[-1]
seed=int(sys.argv[1]); T=float(sys.argv[2]); mode=sys.argv[3]
rng=np.random.default_rng(seed)
t0=time.time(); res=[]; keep=[]
while time.time()-t0<T:
    if mode=='rand':
        s=rng.uniform(5,6.5)
        z=np.concatenate([rng.uniform(0.5,s-0.5,2*N), rng.uniform(0,np.pi/2,N)])
        m=rng.random(N)<rng.random(); z[2*N:][m]=0
    for mu in (3,10,30,100,300,1000):
        z,s=soft2(z,s,mu,400)
    res.append(s)
    if s<4.703: keep.append(np.concatenate([z,[s]]))
if keep: np.save(f'scr_{mode}_{seed}.npy',np.array(keep))
r=np.sort(res); print(seed,len(r),np.round(r[:10],4),flush=True)
