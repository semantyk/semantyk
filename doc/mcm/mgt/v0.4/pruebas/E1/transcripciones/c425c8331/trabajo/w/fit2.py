import numpy as np, pandas as pd
from scipy.optimize import least_squares
d=pd.concat([pd.read_csv('/tmp/e1/c425c8331/regimen_bajo.csv'),pd.read_csv('/tmp/e1/c425c8331/regimen_alto.csv')])
x=d.x.values;y=d.y.values;z=d.z.values
def fac(spec,p,s):
    g=np.ones_like(s); k=0
    for t in spec:
        if t in 'zp':
            f=1+s/np.exp(p[k]);k+=1
        else:
            w=np.exp(p[k]);ze=np.exp(p[k+1]);k+=2
            f=1+2*ze*s/w+(s/w)**2
        g=g*f if t in 'zZ' else g/f
    return g,k
def model(p,spec,x):
    g,_=fac(spec,p[1:],1j*x); return np.exp(p[0])*g
def res(p,spec):
    g=model(p,spec,x)
    return np.r_[(np.abs(g)-y)/y/0.01,(np.angle(g)-z)/np.abs(z)/0.01]
def npar(spec): return 1+sum(1 if t in 'zp' else 2 for t in spec)
rng=np.random.default_rng(1)
xq=pd.read_csv('/tmp/e1/c425c8331/zona_x.csv').x.values
import sys
out={}
for spec in sys.argv[1:]:
    n=npar(spec);best=None
    for t in range(150):
        p0=np.r_[np.log(0.6),[rng.uniform(-3,9) if 0 else 0]*0]
        p0=[np.log(0.6)]
        for c in spec:
            p0+= [rng.uniform(-3,9)] if c in 'zp' else [rng.uniform(-3,9),rng.uniform(-3,2)]
        try: r=least_squares(res,np.array(p0),args=(spec,))
        except Exception as e: continue
        if not np.isfinite(r.cost): continue
        if best is None or r.cost<best.cost: best=r
    pr=np.abs(model(best.x,spec,xq))
    np.save(f'/tmp/e1/c425c8331/w/pred_{spec}.npy',pr)
    print(spec,n,round(2*best.cost/(160-n),3),np.exp(best.x).round(4), pr[[0,6,12,18,24]].round(4),flush=True)
