import numpy as np, pandas as pd, sys
from scipy.optimize import least_squares
lo=pd.read_csv('regimen_bajo.csv'); hi=pd.read_csv('regimen_alto.csv'); zx=pd.read_csv('zona_x.csv').x.values
d=pd.concat([lo,hi]); x=d.x.values; y=d.y.values; z=d.z.values
fam=sys.argv[1]; rng=np.random.default_rng(int(sys.argv[2]))
def H(p,x):
    s=1j*x
    if fam=='d2': return p[0]+p[1]/(1+s*np.exp(p[2]))+p[3]/(1+s*np.exp(p[4]))
    if fam=='cc2': return p[0]+p[1]/(1+(s*np.exp(p[2]))**p[5])+p[3]/(1+(s*np.exp(p[4]))**p[6])
    if fam=='cd2': return p[0]+p[1]/(1+s*np.exp(p[2]))**p[5]+p[3]/(1+s*np.exp(p[4]))**p[6]
    if fam=='d3': return p[0]+p[1]/(1+s*np.exp(p[2]))+p[3]/(1+s*np.exp(p[4]))+p[5]/(1+s*np.exp(p[6]))
npar={'d2':5,'cc2':7,'cd2':7,'d3':7}[fam]
def res(p):
    h=H(p,x); return np.r_[(np.log(abs(h))-np.log(y))/0.01,(np.angle(h)-z)/(0.01*abs(z))]
base=np.array([1.1977,0.5807,np.log(1/6.805),-1.1768,np.log(1/228.8)])
bb=None
for t in range(60):
    p0=np.r_[base*(1+0.1*rng.normal(size=5)) if t%2==0 else [1.2,rng.normal(0,1),rng.uniform(-7,0),rng.normal(0,1),rng.uniform(-7,0)], rng.uniform(0.7,1,2) if npar==7 and fam!='d3' else [rng.normal(0,0.3),rng.uniform(-8,1)] if fam=='d3' else []]
    try: r=least_squares(res,p0,max_nfev=4000)
    except Exception: continue
    if np.isfinite(r.cost) and (bb is None or r.cost<bb.cost): bb=r
print(fam,'chi2',round(2*bb.cost,1),np.round(bb.x,4))
print(' '.join(f'{v:.4f}' for v in abs(H(bb.x,zx))))
