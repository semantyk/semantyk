import pandas as pd, numpy as np
from scipy.optimize import least_squares
l=pd.read_csv('lento.csv');r=pd.read_csv('rapido.csv');z=pd.read_csv('zona_x.csv',dtype=str)
zx=z.x.astype(float).values
X=np.r_[l.x,r.x];Y=np.r_[l.y,r.y]
models={
 'abcpow':(lambda p,x: p[0]*x+p[1]*x**2+p[2]*x**p[3],[0.19,0.38,0.5,1.5]),
 'CG':(lambda p,x: p[0]*x*(1+p[1]*x**p[2])+p[3]*x**2/(1+(p[4]/x)**p[5]),[0.18,1,0.7,0.3,1,1]),
 'cross2':(lambda p,x: p[0]*x*(1+(x/p[1])**p[2])**(1/p[2]) + p[3]*x**1.5,[0.18,0.5,1,0.1]),
 'sat':(lambda p,x: p[0]*x+p[1]*x**2+p[2]*x**2/(1+x/p[3]),[0.18,0.34,1,1]),
}
out={}
for k,(f,p0) in models.items():
    best=None
    for t in range(30):
        pp=np.array(p0)*np.exp(np.random.randn(len(p0))*0.3) if t else np.array(p0)
        try:
            s=least_squares(lambda p: np.log(np.abs(f(p,X)))-np.log(Y),pp,max_nfev=20000)
        except Exception: continue
        if best is None or s.cost<best.cost: best=s
    chi=np.sum(best.fun**2)/1e-4; n=len(p0)
    print(k,np.round(best.x,4),'chi2',round(chi,1),'AIC',round(chi+2*n,1))
    out[k]=f(best.x,zx)
for k,v in out.items(): print(k,np.round(v/out['abcpow'],3))
