import numpy as np, sys, time
from opt2 import solve
from polish import polish
from check import check
seed=int(sys.argv[1]); S=float(sys.argv[2]); TT=float(sys.argv[3])
rng=np.random.default_rng(seed)
r2=np.sqrt(2)
t0=time.time(); best=9
while time.time()-t0<TT:
    L=[]
    # staircases with random shapes: choose partition of 6 for each
    for i in range(3):
        for j in range(3-i):
            L.append((i+.5,j+.5,0)); L.append((S-i-.5,S-j-.5,0))
    k=17-len(L)
    us=np.sort(rng.uniform(-2.3,2.3,k)); vs_=S/r2+rng.normal(0,0.15,k)
    for u,v in zip(us,vs_):
        L.append(((v+u)/r2,(v-u)/r2,rng.uniform(0,np.pi/2)))
    p=np.array(L).reshape(-1)+rng.normal(0,0.02,3*17)
    p,e=solve(p,S,it=3000)
    msg=f'{e:.3g}'
    if e<1e-13:
        C,S2,_=polish(p.reshape(-1,3)); s2,mn,w=check(C)
        msg+=f' POL {s2:.6f} {w:.2g} {mn:.2g}'
        if w>-1e-9 and mn>-1e-9 and s2<best: best=s2; np.savetxt(f'st_{seed}.txt',C,fmt='%.16f')
    print(seed,msg,flush=True)
