import numpy as np, pandas as pd, sys
from sim import *; from model import *
hi=pd.read_csv('../regimen_alto.csv')
for args in [(21.18,0.1805,0.7639,0.0592),(20,0.1805,0.7639,0.0592)]:
  gU,gV=gens(*args)
  for rho,y in hi.values:
    m,s=ysim(rho,gU,gV,n=10**7,reps=3); print(args[0],rho,y,m,s,y/m)
