import numpy as np, pandas as pd
from scipy.optimize import least_squares
b=pd.read_csv('regimen_bajo.csv');a=pd.read_csv('regimen_alto.csv');z=pd.read_csv('zona_x.csv')
x=np.r_[b.x,a.x];y=np.r_[b.y,a.y];lx=np.log(x);ly=np.log(y);lz=np.log(z.x.values)
def m(lA,al,lx0,bb,c,lx): return lA-al*lx-c*np.log1p(np.exp(bb*(lx-lx0)))
def fit(fixed):
    names=['lA','al','lx0','bb','c'];p0=dict(lA=6,al=.75,lx0=4.25,bb=2,c=1.34)
    free=[n for n in names if n not in fixed]
    def f(p):
        d=dict(fixed);d.update(zip(free,p));return m(*[d[n] for n in names],lx)-ly
    r=least_squares(f,[p0[n] for n in free],method='lm')
    d=dict(fixed);d.update(zip(free,r.x))
    pr=np.exp(m(*[d[n] for n in names],lz))
    print(fixed,{k:round(v,4) for k,v in d.items()},'chi2',round(np.sum((r.fun/.01)**2),1),np.round(pr[[0,12,24]],4))
    return pr
fit({})
fit({'al':0.75})
fit({'al':0.75,'bb':2})
fit({'al':0.75,'bb':2,'c':4/3})
fit({'al':0.75,'bb':2,'c':1.35})
fit({'bb':2})
fit({'al':0.75,'c':4/3})
fit({'al':0.75,'bb':2,'c':1.375})
