import os
os.environ['OMP_NUM_THREADS']='1'
import numpy as np, sys, time
from opt2 import *
seed=int(sys.argv[1]); T=float(sys.argv[2])
rng=np.random.default_rng(seed)
t0=time.time(); res=[]; best=9
while time.time()-t0<T:
    s=rng.uniform(4.69,4.75)
    X=[];Y=[];TT=[]
    for yy in (0.5,s-0.5):
        gp=rng.integers(5); xs=np.arange(4)+0.5+(np.arange(4)>=gp)*(s-4)
        X+=list(xs); Y+=[yy]*4; TT+=[0]*4
    ns=rng.choice([0,1,1,2])
    for k in range(ns):
        X.append(rng.choice([0.5,s-0.5])); Y.append(rng.uniform(1.5,s-1.5)); TT.append(0)
    nt=N-len(X)
    th=-rng.uniform(0.55,0.75)
    c,sn=np.cos(th),np.sin(th)
    ox,oy=rng.uniform(0,1,2)
    cand=[]
    for i in range(-5,6):
        for j in range(-5,6):
            px=s/2+(i+ox)*c-(j+oy)*sn; py=s/2+(i+ox)*sn+(j+oy)*c
            if 0.7<px<s-0.7 and 1.6<py<s-1.6: cand.append((px,py))
    if len(cand)<nt: continue
    d=[(px-s/2)**2+(py-s/2)**2 for px,py in cand]
    sel=np.argsort(np.array(d)+rng.uniform(0,1.5,len(d)))[:nt]
    for k in sel: X.append(cand[k][0]); Y.append(cand[k][1]); TT.append(th)
    z=np.array(X+Y+TT,float)
    z,s=run_soft(z,s)
    e=energy(z,s)[0]
    if e>1e-12: continue
    res.append(s)
    if s<best: best=s; np.save(f'blk2_{seed}.npy',np.concatenate([z,[s]]))
r=np.sort(res); print(seed,len(r),best,np.round(r[:10],4),flush=True)
