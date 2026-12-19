import numpy as np, pandas as pd, sys
from scipy.optimize import least_squares
lo=pd.read_csv('regimen_bajo.csv'); hi=pd.read_csv('regimen_alto.csv'); d=pd.concat([lo,hi])
x=d.x.values;y=d.y.values;z=d.z.values
zx=pd.read_csv('zona_x.csv').x.values
nz=int(sys.argv[1]); npo=int(sys.argv[2]); ns=int(sys.argv[3])
def quad(x,lt,lz):
    t=np.exp(lt); ze=lz  # allow negative zeta
    re=1-(x*t)**2; im=2*ze*x*t
    return 0.5*np.log(re**2+im**2), np.arctan2(im,re)
def F(p,x):
    lm=np.log(p[0])*np.ones_like(x); ph=np.zeros_like(x); i=1
    for k in range(nz):
        a,b=quad(x,p[i],p[i+1]); lm+=a; ph+=b; i+=2
    for k in range(npo):
        a,b=quad(x,p[i],p[i+1]); lm-=a; ph-=b; i+=2
    return lm,ph
def res(p):
    lm,ph=F(p,x); return np.r_[(lm-np.log(y))/0.01,(ph-z)/(0.01*np.abs(z))]
best=None
for s in range(ns):
    rng=np.random.default_rng(s)
    p0=[0.6]+[v for k in range(nz+npo) for v in (rng.uniform(-8,2),rng.uniform(0.05,2))]
    lb=[1e-6]+[-20,-5]*(nz+npo); ub=[np.inf]+[20,5]*(nz+npo)
    if sys.argv[4]=='mp': lb=[1e-6]+[-20,0]*(nz+npo)
    try:r=least_squares(res,p0,bounds=(lb,ub))
    except Exception: continue
    if best is None or r.cost<best.cost: best=r
r=best.fun*0.01
print(nz,npo,sys.argv[4],np.round(best.x,4),'chi2/N',2*best.cost/160)
lm,ph=F(best.x,zx); print(' y',np.round(np.exp(lm),4)); print(' z',np.round(ph,4))
np.save(f'w/p_q{nz}{npo}{sys.argv[4]}.npy',best.x)
