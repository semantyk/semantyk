import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
La,ya=A.L.values.astype(float),A.y.values;Lb,yb=B.L.values.astype(float),B.y.values
L=np.r_[La,Lb];y=np.r_[ya,yb];s=0.005; Lx=np.arange(30,151,10.)
def model(p,L,m,be=1.0):
    la,al,lxi=p
    return la+al*np.log(L)+(be-al)/m*np.log1p((L/np.exp(lxi))**m)
ref=None
for m in [0.7,1,1.25,1.5,1.75,2,2.5,3,4,6]:
    r=least_squares(lambda p:(model(p,L,m)-np.log(y))/s,[0.9,1.7,np.log(60)])
    pr=np.exp(model(r.x,Lx,m))
    if m==1.5: ref=pr
    print(m,round(r.cost*2,2),'xi=%.1f al=%.3f'%(np.exp(r.x[2]),r.x[1]),np.round(pr[[0,3,6,9,12]],0))
# residual check best (free m)
def res(p): return (model(p[:3],L,np.exp(p[3]))-np.log(y))/s
r=least_squares(res,[0.9,1.7,np.log(60),np.log(1.5)])
print('free m',np.exp(r.x[3]),r.cost*2); print(np.round(r.fun,2))
J=r.jac; cov=np.linalg.inv(J.T@J); print('sd params',np.sqrt(np.diag(cov)))
# prediction uncertainty via sampling
rng=np.random.default_rng(0); P=rng.multivariate_normal(r.x,cov,4000)
preds=np.array([np.exp(model(p[:3],Lx,np.exp(p[3]))) for p in P])
best=np.exp(model(r.x[:3],Lx,np.exp(r.x[3])))
print(np.round(best,1)); print('rel sd',np.round(preds.std(0)/best,3))
np.save('best.npy',best)
