import numpy as np, sys, time
from opt3 import *
seed=int(sys.argv[1]); T=float(sys.argv[2]); rng=np.random.default_rng(seed)
A=np.loadtxt('base.txt'); p0=A.reshape(-1)
t0=time.time(); best=9
while time.time()-t0<T:
    sig=rng.choice([0.05,0.1,0.2,0.3])
    S=4.707*(1+sig*0.5)
    p=p0.copy(); p[0::3]*=S/4.707; p[1::3]*=S/4.707
    # random permutation symmetric ops
    p+=rng.normal(0,sig,3*N)
    p,_=solve(p,S)
    p,S=compress(p,S,mus=(1e2,1e3,1e4,1e5,1e6,1e7))
    print(seed,sig,'compressed',round(S,5),round(time.time()-t0),flush=True)
    if S<best+0.003:
        res=finalize(p,S)
        if res:
            print(seed,'final',res[0],flush=True)
            if res[0]<best: best=res[0]; np.save(f'g_{seed}.npy',res[1])
