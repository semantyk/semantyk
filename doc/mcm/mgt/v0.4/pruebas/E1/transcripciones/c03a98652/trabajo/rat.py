import numpy as np,pandas as pd,sys,itertools
from scipy.optimize import least_squares
b=pd.read_csv('regimen_bajo.csv');a=pd.read_csv('regimen_alto.csv');zx=pd.read_csv('zona_x.csv').x.values
d=pd.concat([b,a]);x=d.x.values;y=d.y.values;z=d.z.values
mode=sys.argv[1]; zr,zc,pr,pc=map(int,sys.argv[2:6]); ntry=int(sys.argv[6])
npar=1+2*zr+3*zc+2*pr+3*pc
def lnH(p,w):
    s=1j*w; L=p[0]+0j; i=1
    def r1(i):
        return np.log(1+s*p[i+1]*np.exp(p[i]))  # p[i]=log|tau|, p[i+1]= sign-ish
    for k in range(zr): L=L+np.log(1+s*np.tanh(3*p[i+1])*np.exp(p[i])); i+=2
    for k in range(zc): wq=np.exp(p[i]); L=L+np.log(1+2*p[i+1]*s/wq+(s/wq)**2); i+=2
    for k in range(pr): L=L-np.log(1+s*np.tanh(3*p[i+1])*np.exp(p[i])); i+=2
    for k in range(pc): wq=np.exp(p[i]); L=L-np.log(1+2*p[i+1]*s/wq+(s/wq)**2); i+=2
    return L
npar=1+2*(zr+zc+pr+pc)
def pred(p,w):
    L=lnH(p,w)
    if mode=='polar': return np.exp(L.real),L.imag
    H=np.exp(L); return H.real,H.imag
def res(p):
    yy,zz=pred(p,x)
    return np.r_[(yy-y)/(0.01*y),(zz-z)/(0.01*np.abs(z))]
rng=np.random.default_rng(int(sys.argv[7]) if len(sys.argv)>7 else 0)
sols=[]
for t in range(ntry):
    p0=np.r_[np.log(0.6)+rng.normal(0,.3)]
    for k in range(zr+zc+pr+pc):
        p0=np.r_[p0,rng.uniform(-9,4),rng.normal(0,1)]
    try:
        r=least_squares(res,p0,max_nfev=3000)
    except Exception as e: continue
    if np.isfinite(r.cost): sols.append((2*r.cost,r.x))
sols.sort(key=lambda s:s[0])
print(mode,zr,zc,pr,pc)
seen=[]
for c,p in sols[:40]:
    yp,_=pred(p,zx)
    if any(np.max(np.abs(yp-s)/np.abs(s))<1e-3 for s in seen): continue
    seen.append(yp)
    print(' chi2 %.1f'%c,'ypred',yp[::3].round(3))
    if len(seen)>=6: break
