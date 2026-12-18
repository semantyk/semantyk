import numpy as np, sys, time
from opt2 import *
seed=int(sys.argv[1]); T=float(sys.argv[2]); src=sys.argv[3]
rng=np.random.default_rng(seed)
w=np.load(src); z0=w[:-1]; s0=w[-1]
best=s0; bz=z0
t0=time.time()
while time.time()-t0<T:
    z=bz.copy()
    sig=rng.choice([0.02,0.05,0.1,0.2])
    z[:2*N]+=rng.normal(0,sig,2*N); z[2*N:]+=rng.normal(0,sig,N)
    z[:2*N]*= (best+0.1)/best
    z,s=run_soft(z,best+0.1)
    z,s=shrink(z,s+1e-6,step=1e-3)
    if s<best-1e-9:
        best=s; bz=z; np.save(f'bh_{seed}.npy',np.concatenate([z,[s]]))
    print(seed,round(sig,3),round(s,6),round(best,6),flush=True)
