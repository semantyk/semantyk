import numpy as np, pandas as pd
from scipy.optimize import least_squares
lo=pd.read_csv('regimen_bajo.csv'); hi=pd.read_csv('regimen_alto.csv'); zx=pd.read_csv('zona_x.csv').x.values
d=pd.concat([lo,hi]); x=d.x.values; y=d.y.values; z=d.z.values
def H(p,x,N):
    hinf=p[0]; r=hinf+0j
    for k in range(N):
        D=p[1+2*k]; lt=p[2+2*k]
        r=r+D/(1+1j*x*np.exp(lt))
    return r
def res(p,N):
    h=H(p,x,N)
    return np.r_[(h.real-y)/(0.01*abs(y)), (h.imag-z)/(0.01*abs(z))]
best={}
rng=np.random.default_rng(0)
for N in [1,2,3]:
    bb=None
    for t in range(300):
        p0=[1.2]+sum([[rng.normal(0,1),rng.uniform(-9,3)] for k in range(N)],[])
        try: r=least_squares(res,p0,args=(N,))
        except: continue
        if bb is None or r.cost<bb.cost: bb=r
    best[N]=bb
    print(N, 2*bb.cost/(160), bb.x)
    print(np.round(H(bb.x,zx,N).real,4))
np.save('w/best.npy',{N:best[N].x for N in best},allow_pickle=True)
