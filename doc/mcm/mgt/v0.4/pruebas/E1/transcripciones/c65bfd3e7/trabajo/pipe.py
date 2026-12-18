import numpy as np, sys, time
from mc2 import run
from polish import polish
from check import check
seed=int(sys.argv[1]); TT=float(sys.argv[2]); R=int(sys.argv[3])
rng=np.random.default_rng(seed)
gb=9
for r in range(R):
    P1=float(rng.choice([300,1000,3000,10000])); P0=float(rng.choice([1,3,10]))
    s,B=run(seed*1000+r,TT,P0,P1)
    try:
        C,S,res=polish(B)
        s2,mn,w=check(C)
    except Exception as e:
        s2=9; w=-1
    print(seed,r,P0,P1,round(s,5),round(s2,6),w>-1e-9 and mn>-1e-9,flush=True)
    if w>-1e-9 and mn>-1e-9 and s2<gb: gb=s2; np.savetxt(f'pp_{seed}.txt',C,fmt='%.16f')
