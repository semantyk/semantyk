import numpy as np, pandas as pd, sys
from scipy.optimize import least_squares
lo=pd.read_csv('regimen_bajo.csv'); hi=pd.read_csv('regimen_alto.csv'); zx=pd.read_csv('zona_x.csv').x.values
d=pd.concat([lo,hi]); x=d.x.values; y=d.y.values; z=d.z.values
rng=np.random.default_rng(int(sys.argv[3]) if len(sys.argv)>3 else 0)
mode=sys.argv[1]; fam=sys.argv[2]
def term(kind,D,lt,a,s):
    if kind=='debye': return D/(1+s*np.exp(lt))
    if kind=='cc': return D/(1+(s*np.exp(lt))**a)
    if kind=='cd': return D/(1+s*np.exp(lt))**a
def F(p,x):
    s=1j*x; r=p[0]+0j
    if fam=='debye2': return r+term('debye',p[1],p[2],1,s)+term('debye',p[3],p[4],1,s)
    if fam=='debye3': return r+term('debye',p[1],p[2],1,s)+term('debye',p[3],p[4],1,s)+term('debye',p[5],p[6],1,s)
    if fam=='cc2': return r+term('cc',p[1],p[2],p[5],s)+term('cc',p[3],p[4],p[6],s)
    if fam=='cd2': return r+term('cd',p[1],p[2],p[5],s)+term('cd',p[3],p[4],p[6],s)
    if fam=='lor': # Debye + Lorentz
        w0=np.exp(p[2]); g=np.exp(p[5])
        return r+p[1]*w0**2/(w0**2+s**2+g*s)+term('debye',p[3],p[4],1,s)
    if fam=='lor1':
        w0=np.exp(p[2]); g=np.exp(p[3])
        return r+p[1]*w0**2/(w0**2+s**2+g*s)
npar={'debye2':5,'debye3':7,'cc2':7,'cd2':7,'lor':6,'lor1':4}[fam]
def res(p):
    h=F(p,x)
    if mode=='reim': return np.r_[(h.real-y)/(0.01*y),(h.imag-z)/(0.01*abs(z))]
    return np.r_[(h.real-np.log(y))/0.01,(h.imag-z)/(0.01*abs(z))]
bb=None
for t in range(int(sys.argv[4]) if len(sys.argv)>4 else 60):
    p0=np.r_[rng.normal(0.18 if mode=='log' else 1.2,0.1), rng.normal(0,2), rng.uniform(-8,2), rng.normal(0,2), rng.uniform(-8,2), rng.uniform(0.5,1,max(0,npar-5))][:npar]
    if fam=='lor': p0[5]=rng.uniform(-5,8); p0[2]=rng.uniform(-2,8)
    if fam=='lor1': p0[2]=rng.uniform(-2,8); p0[3]=rng.uniform(-5,8)
    try: r=least_squares(res,p0,max_nfev=3000)
    except Exception: continue
    if not np.isfinite(r.cost): continue
    if bb is None or r.cost<bb.cost: bb=r
h=F(bb.x,zx)
pred=np.exp(h.real) if mode=='log' else h.real
print(mode,fam,'chi2tot',round(2*bb.cost,1),'dof',160-npar, np.round(bb.x,4))
print(' '.join(f'{v:.4f}' for v in pred))
np.save(f'w/p_{mode}_{fam}.npy',bb.x)
