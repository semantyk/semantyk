import numpy as np,time
from sep import *
rng=np.random.default_rng(1)
w=np.load('start.npy'); z=w[:-1].copy(); s=w[-1]
z[:2*N]+=rng.normal(0,0.05,2*N); z[2*N:]+=rng.normal(0,0.05,N)
v=init_sep(z)
# gradient check
E,g,gs=energy(v,s); ng=np.zeros_like(v)
for k in range(len(v)):
    e=np.zeros_like(v);e[k]=1e-6; ng[k]=(energy(v+e,s)[0]-energy(v-e,s)[0])/2e-6
print('gcheck',np.max(np.abs(g-ng)))
t0=time.time()
for mu in (10,100,1e3,1e4,1e5,1e6,1e7,1e8):
    v,s=soft(v,s+0.0,mu); print(mu,s,energy(v,s)[0],time.time()-t0,flush=True)
