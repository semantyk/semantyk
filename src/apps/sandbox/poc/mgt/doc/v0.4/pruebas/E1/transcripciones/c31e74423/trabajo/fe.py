import os
os.environ['OMP_NUM_THREADS']='1'
import numpy as np, sys, time
from opt2 import *
from scipy.optimize import minimize
def rl(z,s,it=3000):
    r=minimize(lambda q: energy(q,s)[:2], z, jac=True, method='L-BFGS-B', options={'maxiter':it,'ftol':1e-16,'gtol':1e-12})
    return r.x, r.fun
seed=int(sys.argv[1]); T=float(sys.argv[2]); S=float(sys.argv[3])
rng=np.random.default_rng(seed)
t0=time.time(); nst=0; found=0
while time.time()-t0<T:
    nst+=1
    z=np.concatenate([rng.uniform(0.5,S-0.5,2*N), rng.uniform(0,np.pi/2,N)])
    m=rng.random(N)<rng.random(); z[2*N:][m]=0
    z,e=rl(z,S)
    stall=0
    while stall<300 and e>1e-20 and time.time()-t0<T:
        w=z.copy()
        mv=rng.integers(3)
        if mv==0:
            k=rng.integers(1,3)
            for q in rng.choice(N,k,replace=False):
                w[q]=rng.uniform(0.5,S-0.5); w[N+q]=rng.uniform(0.5,S-0.5); w[2*N+q]=rng.uniform(0,np.pi/2)
        elif mv==1:
            w+=rng.normal(0,0.05,3*N)
        else:
            q=rng.integers(N); w[2*N+q]+=rng.normal(0,0.5); w[q]+=rng.normal(0,.3); w[N+q]+=rng.normal(0,.3)
        w,e2=rl(w,S)
        if e2<e*(1-1e-6): z,e=w,e2; stall=0
        else: stall+=1
    if e<1e-20:
        found+=1
        np.save(f'fe_{seed}_{found}.npy',np.concatenate([z,[S]]))
        print('FOUND',seed,nst,time.time()-t0,flush=True)
        break
    print(seed,nst,e,flush=True)
print('done',seed,nst,found)
