import numpy as np, pandas as pd, sys
from scipy.optimize import least_squares
b=pd.read_csv('../regimen_bajo.csv');a=pd.read_csv('../regimen_alto.csv')
d=pd.concat([b,a]);X=d.x.values;Y=d.y.values;Z=d.z.values
zx=pd.read_csv('../zona_x.csv').x.values
mode=sys.argv[1]; nq=int(sys.argv[2])  # number of quadratic denominator factors -> order 2nq
S0=30.
def H(p,x):
    s=1j*x/S0; n=2*nq
    num=np.polyval(p[:n+1][::-1],s); den=np.ones_like(s)
    for k in range(nq):
        A=np.exp(p[n+1+2*k]); B=np.exp(p[n+2+2*k]); den=den*(1+A*s+B*s*s)
    return num/den
def obs(f):
    return (f.real,f.imag) if mode=='reim' else (np.abs(f),np.unwrap(np.angle(f)))
def res(p):
    yy,zz=obs(H(p,X)); return np.r_[(yy-Y)/Y,(zz-Z)/np.abs(Z)]/0.01
rng=np.random.default_rng(2); sols=[]
for t in range(200):
    n=2*nq; p0=np.r_[0.6,rng.normal(0,2,n),rng.normal(0,2,2*nq)]
    try: r=least_squares(res,p0,method='lm',max_nfev=4000)
    except Exception: continue
    if np.isfinite(r.cost): sols.append((2*r.cost,r.x))
sols.sort(key=lambda t:t[0]); seen=[]
for c,p in sols:
    if any(abs(c-s)<0.5 for s in seen): continue
    seen.append(c)
    if len(seen)>4: break
    yy,_=obs(H(p,zx)); print(mode,nq,round(c,1),np.round(yy[[0,6,9,10,11,12,18,24]],4),'min',yy.min().round(3))
