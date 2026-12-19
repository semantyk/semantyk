import os
os.environ['OMP_NUM_THREADS']='1'
import numpy as np, sys, time
from opt2 import *
seed=int(sys.argv[1]); T=float(sys.argv[2])
rng=np.random.default_rng(seed)
t0=time.time(); res=[]
best=9
while time.time()-t0<T:
    s0=rng.uniform(5,6.5)
    z=np.concatenate([rng.uniform(0.5,s0-0.5,2*N), rng.uniform(0,np.pi/2,N)])
    m=rng.random(N)<rng.random(); z[2*N:][m]=0
    z,s=run_soft(z,s0)
    E=energy(z,s)[0]
    res.append(s)
    if s<best:
        best=s; np.save(f'rs_{seed}.npy',np.concatenate([z,[s]]))
print(seed,len(res),best,np.sort(res)[:10])
