import numpy as np, pandas as pd, sys
from scipy.optimize import least_squares
lo=pd.read_csv('regimen_bajo.csv'); hi=pd.read_csv('regimen_alto.csv'); d=pd.concat([lo,hi])
x=d.x.values; y=d.y.values; z=d.z.values
xz=pd.read_csv('zona_x.csv').x.values
mode=sys.argv[1]; deg=int(sys.argv[2]); seed=int(sys.argv[3])
def rat(p,x):
    s=1j*x
    num=np.polyval(p[:deg+1][::-1],s); den=np.polyval(np.concatenate([[1],p[deg+1:]])[::-1],s)
    return num/den
def obs(h):
    if mode=='ri': return h.real,h.imag
    return np.abs(h),np.angle(h)
def res(p):
    Y,Z=obs(rat(p,x)); return np.concatenate([(Y-y)/(0.01*y),(Z-z)/(0.01*np.abs(z))])
rng=np.random.default_rng(seed); best=None
for k in range(150):
    # build from random real/complex roots
    poles=10**rng.uniform(0,3,deg); zeros=10**rng.uniform(0,3,deg)
    den=np.poly(-poles)[::-1]; den=den/den[0]
    num=np.poly(-zeros)[::-1]; num=num/num[0]*0.6
    p0=np.concatenate([num,den[1:]])
    try: r=least_squares(res,p0,x_scale='jac',max_nfev=4000)
    except Exception: continue
    if not np.isfinite(r.cost): continue
    if best is None or r.cost<best.cost: best=r
p=best.x
Y,_=obs(rat(p,xz))
print(mode,deg,seed,'chi2/n %.3f'%(2*best.cost/160),'zeros',np.round(np.roots(p[:deg+1][::-1]),2),'poles',np.round(np.roots(np.concatenate([[1],p[deg+1:]])[::-1]),2))
print(' '.join('%.3f'%v for v in Y))
np.save(f'w/pred_{mode}{deg}_{seed}.npy',Y)
