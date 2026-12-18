import os
os.environ['OMP_NUM_THREADS']='1'
import numpy as np, sys, time
from opt2 import *
seed=int(sys.argv[1]); T=float(sys.argv[2])
rng=np.random.default_rng(seed)
w0=np.load('start.npy'); z0=w0[:-1]; s0=w0[-1]
band=np.arange(12,17)
t0=time.time(); res=[]; best=9
while time.time()-t0<T:
    z=z0.copy(); s=s0+rng.uniform(0.0,0.15)
    z[:2*N]*=s/s0
    # randomize band
    z[2*N+band]=rng.uniform(0,np.pi/2,5)
    z[band]+=rng.normal(0,0.15,5); z[N+band]+=rng.normal(0,0.15,5)
    # perturb some others
    k=rng.integers(0,4)
    for q in rng.choice(12,k,replace=False):
        z[2*N+q]+=rng.normal(0,0.3); z[q]+=rng.normal(0,0.1); z[N+q]+=rng.normal(0,0.1)
    z,s=run_soft(z,s,mus=(10,100,1e3,1e4,1e5,1e6,1e7))
    e=energy(z,s)[0]
    res.append(s)
    if s<best and e<1e-12:
        best=s; np.save(f'band_{seed}.npy',np.concatenate([z,[s]]))
r=np.sort(res); print(seed,len(r),best,np.round(r[:8],4),flush=True)
