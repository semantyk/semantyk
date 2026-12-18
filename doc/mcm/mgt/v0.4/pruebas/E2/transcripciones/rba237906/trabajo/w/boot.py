import numpy as np, pandas as pd
from scipy.optimize import minimize
exec(open('w/eff.py').read().split('fits={}')[0])
rng=np.random.default_rng(1)
fits=np.load('w/fits.npy',allow_pickle=True).item()
d1n={t:np.array([d1[(d1.edad==a)&(d1.severidad==s)&(d1.tratamiento==t)].n.item() for a,s in cells]) for t in [0,1]}
d2n={t:np.array([d2[(d2.edad==a)&(d2.severidad==s)&(d2.tratamiento==t)].n.item() for a,s in cells]) for t in [0,1]}
f=links['logit']
def fit(A,b,N,th0):
    nll=lambda th:(lambda m:-(b*np.log(m)+(N-b)*np.log(N-m)).sum())(A@np.clip(f(X@th),1e-9,1-1e-9))
    return minimize(nll,th0,method='BFGS').x
th_start={}
for t in [0,1]:
    p=fits[('logit',t)][0]; th_start[t]=np.linalg.lstsq(X,np.log(p/(1-p)),rcond=None)[0]
E=[]
for r in range(300):
    ps={}
    for t in [0,1]:
        A,b,N=system(t); p=fits[('logit',t)][0]
        y1=rng.binomial(d1n[t],p); y2=rng.binomial(d2n[t],p)
        bb=np.array([y1[0]+y1[1],y1[2]+y1[3],y1[4]+y1[5],y2[0]+y2[2]+y2[4],y2[1]+y2[3]+y2[5]],float)
        ps[t]=f(X@fit(A,bb,N,th_start[t]))
    E.append([W[P]@(ps[1]-ps[0]) for P in sorted(W)])
E=np.array(E); print('sampling sd',E.std(0).round(4))
np.save('w/bootsd.npy',E.std(0))
