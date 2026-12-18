import numpy as np, sys, time
from opt2 import *
seed=int(sys.argv[1]); T=float(sys.argv[2]); rng=np.random.default_rng(seed)
t0=time.time(); best=(9,None)
TOL=1e-18
while time.time()-t0<T:
    S=4.95
    p=np.empty(3*N); p[0::3]=rng.uniform(0.5,S-0.5,N); p[1::3]=rng.uniform(0.5,S-0.5,N); p[2::3]=rng.uniform(0,np.pi/2,N)
    p,e=solve(p,S)
    if e>TOL: 
        for _ in range(3):
            q=p+rng.normal(0,0.1,3*N); q,e=solve(q,S)
            if e<TOL: p=q;break
    if e>TOL: continue
    good=(S,p.copy()); step=0.02
    while step>1e-4:
        S2=good[0]-step; q,e=solve(good[1],S2)
        if e<TOL: good=(S2,q)
        else:
            ok=False
            for _ in range(2):
                q2,e2=solve(q+rng.normal(0,0.03,3*N),S2)
                if e2<TOL: good=(S2,q2); ok=True; break
            if not ok: step/=2
    print(seed,round(good[0],5),round(time.time()-t0),flush=True)
    if good[0]<best[0]:
        best=good; np.save(f'r_{seed}.npy',good[1])
print('BEST',seed,best[0])
