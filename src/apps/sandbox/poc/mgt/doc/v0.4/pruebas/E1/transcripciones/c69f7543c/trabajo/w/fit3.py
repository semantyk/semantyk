import numpy as np, pandas as pd
from scipy.optimize import least_squares
lo=pd.read_csv('regimen_bajo.csv'); hi=pd.read_csv('regimen_alto.csv'); zx=pd.read_csv('zona_x.csv').x.values
d=pd.concat([lo,hi]); x=d.x.values; y=d.y.values; z=d.z.values
rng=np.random.default_rng(2)
def LH(p,x,N):
    r=p[0]+0j
    for k in range(N): r=r+p[1+2*k]/(1+1j*x*np.exp(p[2+2*k]))
    return r
def res(p,N):
    h=LH(p,x,N)
    return np.r_[(h.real-np.log(y))/0.01,(h.imag-z)/(0.01*abs(z))]
for N in [2,3]:
    bb=None
    for t in range(80):
        p0=[0.18]+sum([[rng.normal(0,1),rng.uniform(-8,2)] for k in range(N)],[])
        r=least_squares(res,p0,args=(N,))
        if bb is None or r.cost<bb.cost: bb=r
    print('logDebye',N,2*bb.cost/160,np.round(bb.x,4))
    print(np.round(np.exp(LH(bb.x,zx,N).real),4))
