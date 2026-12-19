import numpy as np, pandas as pd, sys
from scipy.optimize import least_squares
lo=pd.read_csv('../regimen_bajo.csv'); hi=pd.read_csv('../regimen_alto.csv'); zx=pd.read_csv('../zona_x.csv').x.values
d=pd.concat([lo,hi]); x=d.x.values; y=d.y.values; z=d.z.values
mode=sys.argv[1]; n=int(sys.argv[2]); NR=int(sys.argv[3])
# factor form: real factors via log tau, quadratic factors via (1 + 2 zeta t s + t^2 s^2)
# spec: nz1 real zeros, nz2 quad zeros, np1, np2
nz1,nz2,np1,np2=map(int,sys.argv[4:8])
def F(p,w):
    s=1j*w; f=p[0]*np.ones_like(s); i=1
    for k in range(nz1): f*= (1+s*10**p[i]); i+=1
    for k in range(nz2): t=10**p[i]; zt=p[i+1]; f*=(1+2*zt*t*s+(t*s)**2); i+=2
    for k in range(np1): f/= (1+s*10**p[i]); i+=1
    for k in range(np2): t=10**p[i]; zt=p[i+1]; f/=(1+2*zt*t*s+(t*s)**2); i+=2
    return f
npar=1+nz1+2*nz2+np1+2*np2
def obs(f):
    return (f.real,f.imag) if mode=='ri' else (np.abs(f),np.unwrap(np.angle(f)))
def res(p):
    f=F(p,x); yy,zz=obs(f)
    return np.r_[(yy-y)/(0.01*y),(zz-z)/(0.01*np.abs(z))]
rng=np.random.default_rng(2)
best=None
for t in range(NR):
    p0=[0.6]
    for k in range(nz1): p0.append(rng.uniform(-4,1))
    for k in range(nz2): p0+= [rng.uniform(-4,1),rng.uniform(-1,1)]
    for k in range(np1): p0.append(rng.uniform(-4,1))
    for k in range(np2): p0+= [rng.uniform(-4,1),rng.uniform(-1,1)]
    try: r=least_squares(res,np.array(p0),max_nfev=1500)
    except Exception: continue
    if best is None or r.cost<best.cost: best=r
print(sys.argv[1:],'chi2r',round(2*best.cost/(160-npar),3),np.round(best.x,4))
f=F(best.x,zx); print(np.round(obs(f)[0],4))
np.save('fit_'+'_'.join(sys.argv[1:3]+sys.argv[4:8])+'.npy',best.x)
