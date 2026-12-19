import numpy as np, sys, time, pickle
from scipy.optimize import minimize
sys.path.insert(0,'/tmp/e1/ca484b3e1')
from sq import *
s=float(sys.argv[1]); seed=int(sys.argv[2]); T=float(sys.argv[3])
rng=np.random.default_rng(seed)
t0=time.time(); best=None; tries=0; succ=0
while time.time()-t0<T:
    tries+=1
    z=np.concatenate([rng.uniform(0.5,s-0.5,N),rng.uniform(0.5,s-0.5,N),rng.uniform(0,np.pi/2,N)])
    # optionally many axis-aligned
    if rng.random()<0.5:
        k=rng.integers(0,N,size=rng.integers(8,15)); z[2*N+k]=0
    for m in (0.3,0.1,0.0):
        r=minimize(eg,z,args=(s,m),jac=True,method='L-BFGS-B',options={'maxiter':5000,'ftol':1e-16,'gtol':1e-12})
        z=r.x
    E=energy(z,s,0)
    if best is None or E<best[0]:
        best=(E,z)
    if E<1e-14:
        succ+=1
        ss,w=check(z)[:2]
        print("SUCCESS",tries,E,ss,w,flush=True)
        pickle.dump(z,open('/tmp/e1/ca484b3e1/sol_%s_%d_%d.pkl'%(s,seed,succ),'wb'))
print("tries",tries,"best",best[0],"succ",succ)
