import numpy as np, pandas as pd, sys
from scipy.optimize import least_squares
b=pd.read_csv('/tmp/e1/cec1e59c0/regimen_bajo.csv');a=pd.read_csv('/tmp/e1/cec1e59c0/regimen_alto.csv')
d=pd.concat([b,a]);X=d.x.values;Y=d.y.values;Z=d.z.values
zx=pd.read_csv('/tmp/e1/cec1e59c0/zona_x.csv').x.values
# rational in u = i x / s0 with scale s0 to condition; param: poles/zeros factorized via quadratic factors? use direct coefficients with scale
S0=30.0
def rat(p,x,n,m):
    s=1j*x/S0
    num=np.polyval(p[:n+1][::-1],s); den=np.polyval(np.r_[1,p[n+1:]][::-1],s)
    return num/den
def res(p,n,m):
    f=rat(p,X,n,m); return np.r_[(f.real-Y)/Y,(f.imag-Z)/np.abs(Z)]/0.01
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
for (n,m) in [(2,2),(3,3),(4,4)]:
    sols=[]
    for t in range(150):
        p0=rng.normal(0,2,n+1+m); p0[0]=0.6
        try: r=least_squares(res,p0,args=(n,m),method='lm',max_nfev=3000)
        except Exception: continue
        if not np.isfinite(r.cost): continue
        sols.append((2*r.cost,r.x))
    sols.sort(key=lambda t:t[0])
    print((n,m),[round(s[0],1) for s in sols[:8]])
    for c,p in sols[:5]:
        den=np.r_[1,p[n+1:]]; poles=np.roots(den[::-1])*S0  # in s units -> s=i x => poles in s
        pred=rat(p,zx,n,m).real
        print('  chi',round(c,1),'poles s:',np.round(poles,3),'pred',np.round(pred[[0,6,12,18,24]],4))
