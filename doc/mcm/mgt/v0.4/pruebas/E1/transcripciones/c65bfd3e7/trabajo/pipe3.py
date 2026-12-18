import numpy as np, sys
from mc2 import run
from polish import polish
from check import check
seed=int(sys.argv[1]); TT=float(sys.argv[2]); P0=float(sys.argv[3]); P1=float(sys.argv[4])
rng=np.random.default_rng(seed)
L=[]
S=8.5
while len(L)<17:
    x,y=rng.uniform(0.75,S-0.75,2); t=rng.uniform(0,np.pi/2)
    if all(np.hypot(x-a,y-b)>1.42 for a,b,_ in L): L.append((x,y,t))
s,B=run(seed,TT,P0,P1,init=np.array(L))
C,S,res=polish(B); s2,mn,w=check(C)
print(seed,round(s,5),round(s2,6),w>-1e-9 and mn>-1e-9,flush=True)
np.savetxt(f'p3_{seed}.txt',C,fmt='%.16f')
