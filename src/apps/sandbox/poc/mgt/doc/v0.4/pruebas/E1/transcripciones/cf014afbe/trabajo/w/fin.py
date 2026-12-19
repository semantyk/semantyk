import numpy as np, pandas as pd, sys
from sim import *; from model import *
z=pd.read_csv('../zona_x.csv').rho.values
part=int(sys.argv[1])
gU,gV=gens(20,0.1805,0.7639,0.0592,'gamma')
for r in z[part::2]:
    m,s=ysim(r,gU,gV,n=10**7,reps=2,seed=100)
    print(r,m,s,flush=True)
