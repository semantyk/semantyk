import numpy as np,pandas as pd,sys
sys.path.insert(0,'.')
from sim import meanwait
u=pd.read_csv('../muestra_u.csv').u.values; v=pd.read_csv('../muestra_v.csv').v.values
rng=np.random.default_rng(1)
N=4_000_000
for rho in [0.3,0.4,0.5,0.6,0.7,0.8,0.9,0.92,0.94,0.95]:
    U=rng.choice(u,N); V=rng.choice(v,N)
    U=U/u.mean(); V=V/v.mean()
    print(rho, meanwait(U/rho,V))
