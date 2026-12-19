import numpy as np, pandas as pd, sys
from scipy.optimize import least_squares
b=pd.read_csv('../regimen_bajo.csv');a=pd.read_csv('../regimen_alto.csv')
d=pd.concat([b,a]);X=d.x.values;Y=d.y.values;Z=d.z.values
zx=pd.read_csv('../zona_x.csv').x.values
S0=30.0
def rat(p,x,n):
    s=1j*x/S0
    num=np.polyval(p[:n+1][::-1],s); den=np.polyval(np.r_[1,p[n+1:]][::-1],s)
    return num/den
mode=sys.argv[1]
def obs(f):
    if mode=='reim': return f.real,f.imag
    return np.abs(f),np.unwrap(np.angle(f))
def res(p,n):
    f=rat(p,X,n); yy,zz=obs(f); return np.r_[(yy-Y)/Y,(zz-Z)/np.abs(Z)]/0.01
rng=np.random.default_rng(1)
for n in [1,2,3]:
    sols=[]
    for t in range(150):
        p0=rng.normal(0,2,2*n+1); p0[0]=0.6
        try: r=least_squares(res,p0,args=(n,),method='lm',max_nfev=3000)
        except Exception: continue
        if not np.isfinite(r.cost): continue
        sols.append((2*r.cost,r.x))
    sols.sort(key=lambda t:t[0])
    seen=[]
    for c,p in sols:
        if any(abs(c-s)<0.5 for s in seen): continue
        seen.append(c)
        if len(seen)>4: break
        poles=np.roots(np.r_[1,p[n+1:]][::-1])*S0; zeros=np.roots(p[:n+1][::-1])*S0
        f=rat(p,zx,n); yy,zz=obs(f)
        print(mode,n,'chi',round(c,1),'poles',np.round(poles,3),'zeros',np.round(zeros,3),'pred y',np.round(yy[[0,6,12,18,24]],4))
