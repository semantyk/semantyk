import numpy as np
from opt import *
rng=np.random.default_rng(0)
z=np.concatenate([rng.uniform(0.5,3,2*N),rng.uniform(0,1.5,N)])
E,g=energy(z,4.0)
ng=np.zeros_like(z)
for k in range(len(z)):
    e=np.zeros_like(z);e[k]=1e-6
    ng[k]=(energy(z+e,4.0)[0]-energy(z-e,4.0)[0])/2e-6
print(E,np.max(np.abs(g-ng)),np.max(np.abs(g)))
