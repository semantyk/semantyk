import numpy as np, pandas as pd, sys
sys.path.insert(0,'.')
from sim import wait_mean
u=pd.read_csv('../muestra_u.csv').u.values; v=pd.read_csv('../muestra_v.csv').v.values
rng=np.random.default_rng(1)
N=10_000_000
# empirical rescaled to mean 1, with small jitter (kde)
def draw(x,n,bw):
    x=x/x.mean()
    return rng.choice(x,n)*np.exp(rng.normal(0,bw,n))
U=draw(u,N,0.03); V=draw(v,N,0.02)
U/=U.mean(); V/=V.mean()
for r in [0.15,0.3,0.5,0.7,0.8,0.9,0.92,0.94,0.95]:
    print(r, wait_mean(r,U,V))
