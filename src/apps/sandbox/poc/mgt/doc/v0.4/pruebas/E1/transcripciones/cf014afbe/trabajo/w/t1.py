import numpy as np, pandas as pd, sys
sys.path.insert(0,'.')
from sim import *
u=pd.read_csv('../muestra_u.csv').u.values; v=pd.read_csv('../muestra_v.csv').v.values
u=u/u.mean(); v=v/v.mean()
hi=pd.read_csv('../regimen_alto.csv')
gU=lambda r,n: r.choice(u,n); gV=lambda r,n: r.choice(v,n)
for rho,y in hi.values:
    print(rho,y, ysim(rho,gU,gV,n=10**7,reps=3))
