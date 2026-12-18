import os
os.environ['OMP_NUM_THREADS']='1'
import numpy as np, sys, time
from opt2 import *
seed=int(sys.argv[1]); T=float(sys.argv[2]); src=sys.argv[3]; out=sys.argv[4]
rng=np.random.default_rng(seed)
w=np.load(src); bz=w[:-1]; best=w[-1]
t0=time.time(); n=0
SCR=(10,100,1e3,1e4)
while time.time()-t0<T:
    n+=1
    z=bz.copy()
    mv=rng.integers(5)
    if mv==0:
        sig=rng.choice([0.02,0.05,0.1])
        z[:2*N]+=rng.normal(0,sig,2*N); z[2*N:]+=rng.normal(0,sig,N)
    elif mv==1:
        k=rng.integers(1,3)
        for q in rng.choice(N,k,replace=False):
            z[q]=rng.uniform(0.5,best-0.5); z[N+q]=rng.uniform(0.5,best-0.5); z[2*N+q]=rng.uniform(0,np.pi/2)
    elif mv==2:
        q0=rng.integers(N); d=np.hypot(z[:N]-z[q0],z[N:2*N]-z[q0+N]); m=d<rng.uniform(1,2.5)
        z[2*N:][m]+=rng.normal(0,0.2)
    elif mv==3:
        # swap an axis square with tilted one
        q,r=rng.choice(N,2,replace=False); z[2*N+q],z[2*N+r]=z[2*N+r],z[2*N+q]
    else:
        # move one square to a random spot near a gap and give random angle
        q=rng.integers(N); z[q]+=rng.normal(0,0.5); z[N+q]+=rng.normal(0,0.5); z[2*N+q]=rng.uniform(0,np.pi/2)
    f=1.03; z[:2*N]*=f
    z,s=run_soft(z,best*f,mus=SCR)
    if s<best+0.0005:
        z,s=run_soft(z,s,mus=(1e5,1e6,1e7,1e8))
        if energy(z,s)[0]<1e-12 and s<best-1e-8:
            best=s; bz=z; np.save(out,np.concatenate([z,[s]]))
            print('new',n,mv,best,flush=True)
print(seed,n,'best',best)
