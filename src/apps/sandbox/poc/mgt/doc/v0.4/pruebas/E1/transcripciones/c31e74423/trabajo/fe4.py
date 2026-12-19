import os
os.environ['OMP_NUM_THREADS']='1'
import numpy as np, sys, time
from opt2 import *
from scipy.optimize import minimize
def rl(z,s,it=1500):
    r=minimize(lambda q: energy(q,s)[:2], z, jac=True, method='L-BFGS-B', options={'maxiter':it,'ftol':1e-15,'gtol':1e-12})
    return r.x, r.fun
seed=int(sys.argv[1]); T=float(sys.argv[2]); S=float(sys.argv[3])
rng=np.random.default_rng(seed)
t0=time.time(); out=[]; Z=[]
while time.time()-t0<T:
    s0=S*rng.uniform(1.0,1.3)
    z=np.concatenate([rng.uniform(0.5,s0-0.5,2*N), rng.uniform(0,np.pi/2,N)])
    m=rng.random(N)<rng.random(); z[2*N:][m]=0
    # gradual compression
    for ss in np.linspace(s0,S,4):
        z[:2*N]*=ss/(z[:2*N].max()+0.5)
        z,e=rl(z,ss,500)
    z,e=rl(z,S,3000)
    out.append(e); Z.append(z)
o=np.argsort(out)
np.save(f'fe4_{seed}.npy',np.array([np.concatenate([Z[i],[S,out[i]]]) for i in o[:20]]))
print(seed,len(out),np.array(out)[o[:12]],flush=True)
