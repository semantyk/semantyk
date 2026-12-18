import numpy as np, pandas as pd
from scipy.optimize import least_squares
lo=pd.read_csv('regimen_bajo.csv'); hi=pd.read_csv('regimen_alto.csv'); zx=pd.read_csv('zona_x.csv').x.values
d=pd.concat([lo,hi]); x=d.x.values; y=d.y.values; z=d.z.values
rng=np.random.default_rng(1)
def rat(p,x,nz,npl):
    s=1j*x; K=np.exp(p[0]); h=K*np.ones_like(s)
    for t in p[1:1+nz]: h=h*(1+s*np.exp(t))
    for t in p[1+nz:1+nz+npl]: h=h/(1+s*np.exp(t))
    return h
def resB(p,nz,npl):
    h=rat(p,x,nz,npl)
    ph=np.angle(h)
    return np.r_[(abs(h)-y)/(0.01*y),(ph-z)/(0.01*abs(z))]
for nz,npl in [(1,1),(2,2),(3,3)]:
    bb=None
    for t in range(60):
        p0=[np.log(0.6)]+list(rng.uniform(-10,3,nz+npl))
        r=least_squares(resB,p0,args=(nz,npl))
        if bb is None or r.cost<bb.cost: bb=r
    print('magphase',nz,npl,2*bb.cost/160, np.round(np.exp(bb.x),5))
    print(np.round(abs(rat(bb.x,zx,nz,npl)),4))
