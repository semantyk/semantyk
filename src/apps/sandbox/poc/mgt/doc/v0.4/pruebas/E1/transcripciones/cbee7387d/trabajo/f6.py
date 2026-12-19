import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
LA,yA=A.L.values.astype(float),A.y.values;LB,yB=B.L.values.astype(float),B.y.values
zx=np.arange(30,151,10.)
al=1.75;be=1.0
def lm(L,la,lxi,p): return la+al*np.log(L)+(be-al)/p*np.logaddexp(0,p*(np.log(L)-lxi))
def res(th,p):
    la,lxi,lk=th
    return np.concatenate([lm(LA,la,lxi,p)-np.log(yA), lm(LB,la,lxi,p)+lk-np.log(yB)])/0.005
def resA(th,p):
    la,lxi=th; return (lm(LA,la,lxi,p)-np.log(yA))/0.005
for p in [0.75,1,1.25,1.5,1.75,2,2.5,3,4,6]:
    best=min((least_squares(res,[0.75,np.log(x),0],args=(p,)) for x in [20,40,60,100,200]),key=lambda r:r.cost)
    la,lxi,lk=best.x
    bA=min((least_squares(resA,[0.75,np.log(x)],args=(p,)) for x in [20,40,60,100,200,500]),key=lambda r:r.cost)
    print(f'p={p} joint chi2={2*best.cost:.1f} xi={np.exp(lxi):.1f} k={np.exp(lk):.3f} | Aonly chi2={2*bA.cost:.1f} xi={np.exp(bA.x[1]):.1f}', np.round(np.exp(lm(zx,la,lxi,p))[[0,3,6,9,12]]))
