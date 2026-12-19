import numpy as np, time
from opt2 import *
rng=np.random.default_rng(1)
z = np.concatenate([rng.uniform(0.5, 5.5, 2*N), rng.uniform(0, np.pi/2, N)])
t0=time.time(); 
for _ in range(1000): energy(z,6.0)
print('eval ms',(time.time()-t0))
s=6.0
for mu in [10, 30, 100, 300, 1e3, 3e3, 1e4, 1e5, 1e6, 1e7, 1e8]:
    t0=time.time(); z,s=soft(z,s,mu); print(mu,s,energy(z,s)[0],time.time()-t0,flush=True)
