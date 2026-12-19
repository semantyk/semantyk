import numpy as np, pandas as pd, sys
from sim import *; from model import *
z=pd.read_csv('../zona_x.csv').rho.values
variants={'k20g':(20,0.1805,0.7639,0.0592,'gamma'),'k21g':(21,0.1805,0.7639,0.0592,'gamma'),'k19g':(19,0.1805,0.7639,0.0592,'gamma'),
 'k20ln':(20,0.1805,0.7639,0.0592,'lognorm'),'k20sep':(20,0.1805,0.7639,0.0589,'gamma',0.0604)}
res={}
for nm,a in variants.items():
    gU,gV=gens(*a)
    res[nm]=[ysim(r,gU,gV,n=3*10**6,reps=1,seed=1)[0] for r in z]
df=pd.DataFrame(res,index=z); print(df.to_string())
df.to_csv('variants.csv')
