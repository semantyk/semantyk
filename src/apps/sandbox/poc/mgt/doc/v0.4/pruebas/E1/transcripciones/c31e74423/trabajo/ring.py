import os
os.environ['OMP_NUM_THREADS']='1'
import numpy as np, sys, time
from opt2 import *
seed=int(sys.argv[1]); T=float(sys.argv[2])
rng=np.random.default_rng(seed)
t0=time.time(); res=[]; best=9
while time.time()-t0<T:
    s=rng.uniform(4.72,4.85)
    X=[];Y=[];Tt=[]
    # bottom and top rows of 4, random gaps
    for yy in (0.5, s-0.5):
        gaps=rng.dirichlet(np.ones(5))*(s-4)
        xs=np.cumsum(gaps[:4])+np.arange(4)+0.5
        X+=list(xs); Y+=[yy]*4; Tt+=[0]*4
    for xx in (0.5, s-0.5):
        gaps=rng.dirichlet(np.ones(3))*(s-4)
        ys=1+np.cumsum(gaps[:2])+np.arange(2)+0.5
        X+=list(ys*0+xx); Y+=list(ys); Tt+=[0]*2
    for k in range(5):
        X.append(rng.uniform(1.5,s-1.5)); Y.append(rng.uniform(1.5,s-1.5)); Tt.append(rng.uniform(0,np.pi/2))
    z=np.array(X+Y+Tt,float)
    z,s=run_soft(z,s)
    e=energy(z,s)[0]
    if e>1e-12: continue
    res.append(s)
    if s<best: best=s; np.save(f'ring_{seed}.npy',np.concatenate([z,[s]]))
r=np.sort(res); print(seed,len(r),best,np.round(r[:10],4),flush=True)
