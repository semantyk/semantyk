import numpy as np, pandas as pd, sys
sys.path.insert(0,'.')
from sim import *
u=pd.read_csv('../muestra_u.csv').u.values; v=pd.read_csv('../muestra_v.csv').v.values
u=u/u.mean(); v=v/v.mean()
z=pd.read_csv('../zona_x.csv').rho.values
gU=lambda r,n: r.choice(u,n); gV=lambda r,n: r.choice(v,n)
for rho in z:
    print(rho, ysim(rho,gU,gV,n=4*10**6,reps=2))
