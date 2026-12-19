import numpy as np, sys
from polish import polish
from check import check
seed=sys.argv[1]
b=np.load(f'bmc_{seed}.npy'); bS=np.load(f'bmcS_{seed}.npy')
o=np.argsort(bS)
res=[]
for k in o[:int(sys.argv[2])]:
    try:
        C,S,_=polish(b[k]); s2,mn,w=check(C); ok=w>-1e-9 and mn>-1e-9
    except Exception: continue
    res.append((round(bS[k],4),round(s2,6),ok))
    if ok and s2<4.7: np.savetxt(f'good_{seed}_{k}.txt',C,fmt='%.16f')
print(seed,res)
