import numpy as np, time
from opt2 import *
rng=np.random.default_rng(1)
w=np.load('start.npy'); z=w[:-1].copy(); s=w[-1]
z[:2*N]+=rng.normal(0,0.05,2*N); z[2*N:]+=rng.normal(0,0.05,N)
s=s+0.1
for mu in [10, 30, 100, 300, 1e3, 3e3, 1e4, 1e5, 1e6, 1e7, 1e8]:
    t0=time.time(); z,s=soft(z,s,mu); print(mu,s,energy(z,s)[0],time.time()-t0,flush=True)
t0=time.time(); z2,e=relax(z,s); print('relax',e,time.time()-t0)
