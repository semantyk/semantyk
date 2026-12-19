import numpy as np, pandas as pd
from scipy.optimize import least_squares
lo=pd.read_csv('regimen_bajo.csv'); hi=pd.read_csv('regimen_alto.csv')
d=pd.concat([lo,hi]); X=d.x.values; Y=d.y.values; lx=np.log(X)
z=pd.read_csv('zona_x.csv').x.values
def sumf(p,x): lA,a,lB,b=p; return np.exp(lA-a*np.log(x))+np.exp(lB-b*np.log(x))
def pnorm(p,x):
    lA,a,lB,b,m=p; l=np.log(x); u=m*(lA-a*l); v=m*(lB-b*l)
    return np.exp(np.logaddexp(u,v)/m)
def sbpl(p,x):
    lA,a,lx0,c,d=p; l=np.log(x)
    return np.exp(lA-a*l + d*np.log1p(np.exp(c*(l-lx0))))
models={'sum':(sumf,[3,1.8,3,0.6]),'pnorm':(pnorm,[3,1.8,3,0.6,1.0]),'pnorm2':(pnorm,[3,1.8,3,0.6,-1.0]),'sbpl':(sbpl,[3,1.8,0,1,1.0])}
for k,(f,p0) in models.items():
    best=None
    for t in range(30):
        pp=np.array(p0)*(1+0.3*np.random.randn(len(p0)))
        try:
            r=least_squares(lambda p: np.log(f(p,X))-np.log(Y),pp,method='lm',max_nfev=20000)
        except Exception as e: continue
        if np.all(np.isfinite(r.fun)) and (best is None or r.cost<best.cost): best=r
    res=best.fun; print(k,best.x, 'rms',np.sqrt(np.mean(res**2)),'lo',np.sqrt(np.mean(res[:40]**2)),'hi',np.sqrt(np.mean(res[40:]**2)))
    print('  zone',np.round(f(best.x,z),3))
