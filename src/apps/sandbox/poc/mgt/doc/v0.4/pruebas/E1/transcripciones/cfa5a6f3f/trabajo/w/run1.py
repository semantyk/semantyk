import numpy as np,pandas as pd,sys
from mc import *
u=pd.read_csv('../muestra_u.csv').u.values; v=pd.read_csv('../muestra_v.csv').v.values
hi=pd.read_csv('../regimen_alto.csv')
models={'emp':(emp(u),emp(v)),'gam21':(gam_u(0.21),mix_v()),'gam20':(gam_u(0.20),mix_v()),'gam22':(gam_u(0.22),mix_v())}
for n,(su,sv) in models.items():
    r=[ymc(rho,su,sv,N=10_000_000,reps=2,seed=1)[0] for rho in hi.rho]
    print(n,np.round(r,4), 'obs',hi.y.values)
