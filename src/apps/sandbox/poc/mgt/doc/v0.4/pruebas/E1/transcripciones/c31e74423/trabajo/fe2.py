import os
os.environ['OMP_NUM_THREADS']='1'
import numpy as np, sys, time
from opt2 import *
from scipy.optimize import minimize
def rl(z,s,it=3000):
    r=minimize(lambda q: energy(q,s)[:2], z, jac=True, method='L-BFGS-B', options={'maxiter':it,'ftol':1e-16,'gtol':1e-13})
    return r.x, r.fun
seed=int(sys.argv[1]); T=float(sys.argv[2]); S=float(sys.argv[3]); init=sys.argv[4] if len(sys.argv)>4 else None
rng=np.random.default_rng(seed)
t0=time.time()
if init:
    w=np.load(init); z=w[:-1]; z[:2*N]*=S/w[-1]
else:
    z=np.concatenate([rng.uniform(0.5,S-0.5,2*N), rng.uniform(0,np.pi/2,N)])
z,e=rl(z,S); best=e; bz=z
n=0
while time.time()-t0<T and e>1e-22:
    n+=1
    w=z.copy()
    mv=rng.integers(4)
    if mv==0:
        q=rng.integers(N); w[q]=rng.uniform(0.5,S-0.5); w[N+q]=rng.uniform(0.5,S-0.5); w[2*N+q]=rng.uniform(0,np.pi/2)
    elif mv==1:
        w+=rng.normal(0,0.02,3*N)
    elif mv==2:
        q=rng.integers(N); w[2*N+q]+=rng.normal(0,0.4); w[q]+=rng.normal(0,.2); w[N+q]+=rng.normal(0,.2)
    else:
        q,r=rng.choice(N,2,replace=False)
        for a in (0,N): w[q+a],w[r+a]=w[r+a],w[q+a]
    w,e2=rl(w,S)
    # metropolis on log energy
    if e2<e or rng.random()<np.exp(-(np.log(e2+1e-30)-np.log(e+1e-30))/0.3):
        z,e=w,e2
    if e<best: best=e; bz=z.copy()
np.save(f'fe2_{seed}.npy',np.concatenate([bz,[S]]))
print(seed,S,n,'best',best,flush=True)
