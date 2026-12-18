import numpy as np, sys, pickle, time
sys.path.insert(0,'/tmp/e1/ca484b3e1')
from sq import *
from pmin import run
seed=int(sys.argv[1]); T=float(sys.argv[2])
rng=np.random.default_rng(seed)
s=4.68
best=9; t0=time.time(); cnt=0
while time.time()-t0<T:
    cnt+=1
    pts=[(0.5,0.5),(s-0.5,0.5),(0.5,s-0.5),(s-0.5,s-0.5)]
    kb=rng.integers(4,9)  # extra border squares
    sides=rng.integers(0,4,kb)
    for sd in range(4):
        m=np.sum(sides==sd)
        if m==0: continue
        m=min(m,2)
        # positions along side in [1.5, s-1.5]
        if m==1: a=[rng.uniform(1.5,s-1.5)]
        else:
            a1=rng.uniform(1.5,s-2.5); a=[a1,rng.uniform(a1+1,s-1.5)]
        for aa in a:
            pts.append({0:(aa,0.5),1:(s-0.5,aa),2:(aa,s-0.5),3:(0.5,aa)}[sd])
    nb=len(pts)
    th=rng.uniform(np.radians(25),np.radians(45))
    x=[p[0] for p in pts]; y=[p[1] for p in pts]; t=[0.0]*nb
    for k in range(N-nb):
        x.append(rng.uniform(1.2,s-1.2)); y.append(rng.uniform(1.2,s-1.2)); t.append(th+rng.normal(0,0.02))
    z=np.array(x+y+t)
    z,(ss,w,_)=run(z,s,mus=(1e1,1e2,1e3,1e4,1e5,1e6))
    if w<1e-10 and ss<best:
        best=ss; pickle.dump(z,open('/tmp/e1/ca484b3e1/motif_%d.pkl'%seed,'wb'))
        print("%.1f %d nb=%d th=%.1f best %.6f"%(time.time()-t0,cnt,nb,np.degrees(th),best),flush=True)
print("done",cnt,best)
