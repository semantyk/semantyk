import numpy as np,time
from sim import *
rng=np.random.default_rng(1)
for kU in [21.26]:
  for rho in [0.9,0.92,0.94,0.95]:
    t=time.time()
    X=gen(rng,10_000_000,kU,0.8,0.75,2.0,278,rho)
    m,_=lindley_mean(X[1_000_000:], 0.0)
    print(kU,rho,m,time.time()-t)
