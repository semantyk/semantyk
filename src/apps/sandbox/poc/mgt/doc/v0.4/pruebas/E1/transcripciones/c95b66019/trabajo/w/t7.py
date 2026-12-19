import numpy as np, sys
sys.path.insert(0,'.')
from model import *
from scipy import optimize
p=float(sys.argv[1])
base=dict(p=p,mu1=-0.27105,s1=0.0588,s2=0.0604)
k=optimize.brentq(lambda k: np.log(low(0.15,k,**base)/2.3172e-7),15,30)
rhos=[0.3,0.35,0.4,0.45,0.5,0.55,0.6,0.65,0.7,0.75,0.8,0.9,0.92,0.94,0.95]
meas={0.9:1.2484,0.92:1.616,0.94:2.2719,0.95:2.7695}
res=[]
for seed in range(4):
    rng=np.random.default_rng(seed+100)
    U,V=gen(rng,10_000_000,k,**base)
    res.append([wait_mean(r,U,V) for r in rhos])
m=np.mean(res,0)
print('p',p,'k',round(k,3),'high ratios',[round(meas[r]/x,4) for r,x in zip(rhos,m) if r in meas])
print(' '.join(f'{x:.5f}' for x in m))
