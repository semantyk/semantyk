import os
os.environ['OMP_NUM_THREADS']='1'
import numpy as np, sys, time
from opt2 import *
from scipy.optimize import minimize
def rl(z,s,it=600):
    r=minimize(lambda q: energy(q,s)[:2], z, jac=True, method='L-BFGS-B', options={'maxiter':it,'ftol':1e-16,'gtol':1e-13})
    return r.x, r.fun
seed=int(sys.argv[1]); T=float(sys.argv[2]); S=float(sys.argv[3])
rng=np.random.default_rng(seed)
t0=time.time(); out=[]
while time.time()-t0<T:
    # 4x4 grid scaled to S, plus one random
    g=np.arange(4)*(S-1)/3+0.5
    X,Y=np.meshgrid(g,g); X=X.ravel(); Y=Y.ravel()
    z=np.concatenate([X,[rng.uniform(0.5,S-.5)],Y,[rng.uniform(0.5,S-.5)],np.zeros(16),[rng.uniform(0,np.pi/2)]])
    z[:2*N]+=rng.normal(0,0.05,2*N); z[2*N:]+=rng.normal(0,0.3,N)*(rng.random(N)<0.5)
    z,e=rl(z,S,3000); best=e; stall=0; n=0
    while stall<60 and e>1e-22 and time.time()-t0<T:
        n+=1
        w=z.copy(); mv=rng.integers(3)
        if mv==0:
            q=rng.integers(N); w[2*N+q]+=rng.normal(0,0.5); w[q]+=rng.normal(0,.3); w[N+q]+=rng.normal(0,.3)
        elif mv==1: w+=rng.normal(0,0.03,3*N)
        else:
            q0=rng.integers(N); d=np.hypot(w[:N]-w[q0],w[N:2*N]-w[N+q0]); m=d<rng.uniform(1.2,2.5); w[2*N:][m]+=rng.normal(0,0.4)
        w,e2=rl(w,S)
        if e2<e*0.999: z,e=w,e2; stall=0
        else: stall+=1
    out.append(e)
    print(seed,'E',e,n,flush=True)
    if e<1e-20:
        np.save(f'fe3_{seed}_{len(out)}.npy',np.concatenate([z,[S]])); print('FOUND',flush=True)
print(seed,sorted(out)[:5])
