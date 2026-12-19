import numpy as np, sys, glob
from sa import sa
from opt2 import solve
from polish import polish
from check import check
S=float(sys.argv[1]); seed=int(sys.argv[2]); TT=float(sys.argv[3]); R=int(sys.argv[4]); T0=float(sys.argv[5])
rng=np.random.default_rng(seed)
files=[f for f in glob.glob('p*_*.txt') if abs(check(np.loadtxt(f))[0]-4.7071)<1e-3]
for r in range(R):
    f=files[rng.integers(len(files))]
    A=np.loadtxt(f)
    # random symmetry
    if rng.random()<0.5: A[:,[0,1]]=A[:,[1,0]]; A[:,2]=np.pi/2-A[:,2]
    A[:,:2]*=S/4.7071
    e,B=sa(S,seed*100+r,TT,T0=T0,T1=1e-6,init=A)
    p,e2=solve(B.reshape(-1),S)
    line=f'{seed} {r} {f} saE={e:.3g} gradE={e2:.3g}'
    if e2<1e-14:
        C,S2,_=polish(p.reshape(-1,3)); s2,mn,w=check(C)
        line+=f' polished {s2:.6f} {w:.2g} {mn:.2g}'
        np.savetxt(f'sb_{seed}_{r}.txt',C,fmt='%.16f')
    print(line,flush=True)
