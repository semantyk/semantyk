import os
os.environ['OMP_NUM_THREADS']='1'
import numpy as np, sys, time
from opt2 import *
seed=int(sys.argv[1]); T=float(sys.argv[2])
rng=np.random.default_rng(seed)
t0=time.time(); res=[]; best=9
while time.time()-t0<T:
    s=rng.uniform(4.70,4.8)
    th=rng.uniform(0.45,0.8)*rng.choice([-1,1])
    nt=rng.choice([7,8,9,10])
    # lattice block
    c,sn=np.cos(th),np.sin(th)
    pts=[(i,j) for i in range(-2,3) for j in range(-2,3)]
    pts=sorted(pts,key=lambda p:p[0]**2+p[1]**2+rng.uniform(0,0.8))[:nt]
    cx,cy=s/2+rng.normal(0,0.2),s/2+rng.normal(0,0.2)
    X=[];Y=[];TT=[]
    for i,j in pts:
        X.append(cx+i*c-j*sn); Y.append(cy+i*sn+j*c); TT.append(th)
    na=N-nt
    # axis squares along boundary positions
    cand=[]
    for k in range(4):
        q=0.5+k*(s-1)/3
        cand+= [(q,0.5),(q,s-0.5),(0.5,q),(s-0.5,q)]
    cand=list(set([(round(a,6),round(b,6)) for a,b in cand]))
    idx=rng.choice(len(cand),na,replace=False)
    for k in idx: X.append(cand[k][0]); Y.append(cand[k][1]); TT.append(0)
    z=np.array(X+Y+TT,float)
    z[:2*N]+=rng.normal(0,0.02,2*N)
    z,s=run_soft(z,s)
    e=energy(z,s)[0]
    if e>1e-12: continue
    res.append(s)
    if s<best: best=s; np.save(f'blk_{seed}.npy',np.concatenate([z,[s]]))
r=np.sort(res); print(seed,len(r),best,np.round(r[:10],4),flush=True)
