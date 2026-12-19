import os
os.environ['OMP_NUM_THREADS']='1'
import numpy as np, sys, time
from npt import run
from mc import h, N
import opt2
seed=int(sys.argv[1]); T=float(sys.argv[2]); P0=float(sys.argv[3]); P1=float(sys.argv[4])
rng=np.random.default_rng(seed)
s=7.0; pos=rng.permutation(36)[:N]
x=((pos%6)*1.15+0.6).astype(float); y=((pos//6)*1.15+0.6).astype(float); t=rng.uniform(0,np.pi/2,N)*(rng.random()<0.5)
t0=time.time(); dl=da=0.05; dv=0.01; best=9
while time.time()-t0<T:
    fr=(time.time()-t0)/T; P=P0*(P1/P0)**fr
    x,y,t,s,dl,da,dv,bs,bst=run(x,y,t,s,P,10000,rng,dl,da,dv)
    if bs<best: best=bs; B=bst
xb,yb,tb=B; hh=h(tb); xb=xb-(xb-hh).min(); yb=yb-(yb-hh).min()
z=np.concatenate([xb,yb,tb]); z2,s2=opt2.run_soft(z,best)
e=opt2.energy(z2,s2)[0]
np.save(f'nptp_{seed}.npy',np.concatenate([z2,[s2]]))
print(seed,'mc',round(best,4),'pol',s2,e,flush=True)
