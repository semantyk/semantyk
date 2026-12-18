import numpy as np, pandas as pd
from scipy.optimize import least_squares
exec(open('fit3.py').read().split('def res')[0])
def res(p,m,n,sg):
    h=H(p,x,m,n)
    return np.r_[(h.real-y)/(0.01*y),(sg*h.imag-z)/(0.01*np.abs(z))]
rng=np.random.default_rng(3)
for sg in [1,-1]:
 for m,n in [(2,2),(3,3)]:
    bb=None
    for t in range(60):
        p0=np.r_[np.log(0.6),[rng.choice([-1,1])*np.exp(rng.uniform(-8,1)*(k+1)/1.5) for k in range(m)],[np.exp(rng.uniform(-8,1)*(k+1)/1.5) for k in range(n)]]
        try: r=least_squares(res,p0,args=(m,n,sg),max_nfev=400,x_scale='jac')
        except Exception: continue
        if bb is None or r.cost<bb.cost: bb=r
    chi=2*bb.cost/(160-len(bb.x))
    print(sg,m,n,round(chi,3),'Nroots',np.roots(np.r_[bb.x[1:1+m][::-1],1]),'Droots',np.roots(np.r_[bb.x[1+m:][::-1],1]))
    print(' pred',np.round(H(bb.x,zx,m,n).real,4))
