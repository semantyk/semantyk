import numpy as np, sys
sys.path.insert(0,'.')
from model import *
k=float(sys.argv[1]); seed0=int(sys.argv[2])
base=dict(p=0.18,mu1=-0.27105,s1=0.0588,s2=0.0604)
rhos=[0.3,0.35,0.4,0.45,0.5,0.55,0.6,0.65,0.7,0.75,0.8,0.9,0.92,0.94,0.95]
res=[]
for seed in range(3):
    rng=np.random.default_rng(seed0+seed)
    U,V=gen(rng,10_000_000,k,**base)
    res.append([wait_mean(r,U,V) for r in rhos])
np.save(f'res_{k}_{seed0}.npy',np.array(res))
