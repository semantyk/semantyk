import os
os.environ['OMP_NUM_THREADS']='1'
import numpy as np, sys, time
from opt2 import *
seed=int(sys.argv[1]); T=float(sys.argv[2])
rng=np.random.default_rng(seed)
r2=np.sqrt(2)
t0=time.time(); res=[]; best=9
while time.time()-t0<T:
    s=rng.uniform(4.62,4.72)
    X=[];Y=[];TT=[]
    for i in range(3):
        for j in range(3-i):
            X+=[i+0.5, s-i-0.5]; Y+=[j+0.5, s-j-0.5]; TT+=[0,0]
    v=s/r2
    us=[-0.707,0.707, rng.uniform(1.6,2.3), -rng.uniform(1.6,2.3)]
    us=list(np.array(us)+rng.normal(0,0.1,4))
    for u in us:
        X.append((u+v)/r2); Y.append((v-u)/r2); TT.append(np.pi/4+rng.normal(0,0.1))
    # extra square
    c=rng.integers(4)
    if c==0: X.append(rng.uniform(0.5,1.5)); Y.append(rng.uniform(s-1.5,s-0.5))
    elif c==1: X.append(rng.uniform(s-1.5,s-.5)); Y.append(rng.uniform(.5,1.5))
    else: X.append(rng.uniform(1,s-1)); Y.append(rng.uniform(1,s-1))
    TT.append(rng.uniform(0,np.pi/2))
    z=np.array(X+Y+TT,float)
    z[:2*N]+=rng.normal(0,0.03,2*N)
    z,s=run_soft(z,s)
    e=energy(z,s)[0]
    if e>1e-12: continue
    res.append(s)
    if s<best: best=s; np.save(f'gap_{seed}.npy',np.concatenate([z,[s]]))
r=np.sort(res); print(seed,len(r),best,np.round(r[:10],4),flush=True)
