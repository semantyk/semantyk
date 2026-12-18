import numpy as np, pandas as pd, sys
from sim import *; from model import *
gU,gV=gens(20,0.1805,0.7639,0.0592,'gamma')
for r in [float(x) for x in sys.argv[2:]]:
    m,s=ysim(r,gU,gV,n=10**7,reps=3,seed=int(sys.argv[1]))
    print(r,m,s,flush=True)
