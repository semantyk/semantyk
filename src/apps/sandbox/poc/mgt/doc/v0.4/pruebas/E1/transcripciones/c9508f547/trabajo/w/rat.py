import numpy as np, pandas as pd, sys
from scipy.optimize import least_squares
d=pd.concat([pd.read_csv('../regimen_bajo.csv'),pd.read_csv('../regimen_alto.csv')])
x,y,z=d.x.values,d.y.values,d.z.values
zx=pd.read_csv('../zona_x.csv').x.values
xs=np.logspace(-2,5,400)
# scale s by 30 to condition: s = i x / S
S=30.0
def F(p,xx,m,n):
    s=1j*xx/S
    P=np.polyval(p[:m+1][::-1],s); Q=np.polyval(np.r_[1,p[m+1:]][::-1],s)
    return P/Q
def res(p,m,n,mode,sg):
    f=F(p,x,m,n)
    if mode=='ri': a,b=f.real,sg*f.imag
    else:
        a=np.abs(f); ph=np.angle(f)
        # unwrap along sorted x
        o=np.argsort(x); ph2=np.empty_like(ph); ph2[o]=np.unwrap(ph[o]); b=sg*ph2
    return np.r_[(a-y)/(0.01*y),(b-z)/(0.01*np.abs(z))]
mode=sys.argv[1]; m=int(sys.argv[2]); n=int(sys.argv[3]); sg=int(sys.argv[4]); N=int(sys.argv[5])
rng=np.random.default_rng(1)
out=[]
for t in range(N):
    p0=rng.normal(0,1,m+1+n)*np.exp(rng.normal(0,1.5,m+1+n))
    try: r=least_squares(res,p0,args=(m,n,mode,sg),max_nfev=2000,method='lm')
    except Exception as e: continue
    if not np.all(np.isfinite(r.fun)): continue
    out.append((2*r.cost,r.x))
out.sort(key=lambda t:t[0])
for c,p in out[:6]:
    f=F(p,zx,m,n); fy=f.real if mode=='ri' else np.abs(f)
    fs=F(p,xs,m,n); fys=fs.real if mode=='ri' else np.abs(fs)
    print(f'{c:.1f}', 'minY_all %.3f'%fys.min(), np.round(fy[::3],4))
c,p=out[0]
print('params',p)
P=p[:m+1]; Q=np.r_[1,p[m+1:]]
print('zeros (in x units)',np.roots(P[::-1])*S,'poles',np.roots(Q[::-1])*S,'gain0',P[0],'ginf',P[-1]/Q[-1] if m==n else None)
f=F(p,zx,m,n); print('FULL', list(np.round(np.abs(f) if mode=='mp' else f.real,5)))
