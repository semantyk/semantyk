import os
os.environ['OMP_NUM_THREADS']='1'
import numpy as np, sys, time
from opt2 import *
seed=int(sys.argv[1]); T=float(sys.argv[2]); src=sys.argv[3]; out=sys.argv[4]
rng=np.random.default_rng(seed)
w=np.load(src); bz=w[:-1]; best=w[-1]
t0=time.time(); n=0
cur=bz.copy(); curs=best
while time.time()-t0<T:
    n+=1
    z=cur.copy()
    mv=rng.integers(3)
    if mv==0:
        sig=rng.choice([0.03,0.1,0.3])
        z[:2*N]+=rng.normal(0,sig,2*N); z[2*N:]+=rng.normal(0,sig,N)
    elif mv==1:
        k=rng.integers(1,4)
        for q in rng.choice(N,k,replace=False):
            z[q]=rng.uniform(0.5,curs-0.5); z[N+q]=rng.uniform(0.5,curs-0.5); z[2*N+q]=rng.uniform(0,np.pi/2)
    else:
        # rotate a random cluster
        q0=rng.integers(N); d=np.hypot(z[:N]-z[q0],z[N:2*N]-z[q0+N]); m=d<rng.uniform(1,2.5)
        z[2*N:][m]+=rng.normal(0,0.3)
    s0=curs*1.05; z[:2*N]*=1.05
    z,s=run_soft(z,s0)
    if energy(z,s)[0]<1e-12 and s<curs+0.005*rng.random():
        cur, curs = z, s
    if energy(z,s)[0]>1e-12: continue
    if s<best-1e-7:
        best=s; bz=z; np.save(out,np.concatenate([z,[s]]))
        print('new',n,mv,best,flush=True)
print(seed,n,'best',best)
