import numpy as np, sys, time
sys.path.insert(0,'.')
from model import *
k=float(sys.argv[1]); p=float(sys.argv[2]) if len(sys.argv)>2 else 0.1805
base=dict(p=p,mu1=-0.27105,s1=0.0588,s2=0.0604)
rhos=[0.3,0.35,0.4,0.45,0.5,0.55,0.6,0.65,0.7,0.75,0.8,0.9,0.92,0.94,0.95]
res=[]
for seed in range(4):
    rng=np.random.default_rng(seed)
    U,V=gen(rng,10_000_000,k,**base)
    res.append([wait_mean(r,U,V) for r in rhos])
res=np.array(res)
for r,m,s in zip(rhos,res.mean(0),res.std(0)/2): print(r,round(m,5),round(s/m,4))
