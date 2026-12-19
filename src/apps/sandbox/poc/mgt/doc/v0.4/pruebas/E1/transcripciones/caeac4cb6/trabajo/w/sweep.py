from model2 import *
hi=[0.9,0.92,0.94,0.95]; obs=np.array([1.2484,1.616,2.2719,2.7695])
mid=[0.3,0.35,0.4,0.45,0.5,0.55,0.6,0.65,0.7,0.75,0.8]
import sys
p,b,c1,c2=map(float,sys.argv[1:5])
for k in [18,20,22]:
    hs=np.mean([curve(hi,k,p,b,c1,c2,N=8_000_000,seed=s) for s in range(2)],axis=0)
    r=np.log(hs/obs)
    print(p,b,k,'hi resid',np.round(r,3),'mean',round(r.mean(),4),flush=True)
