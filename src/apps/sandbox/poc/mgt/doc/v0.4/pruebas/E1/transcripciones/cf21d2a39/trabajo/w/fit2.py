import numpy as np, pandas as pd
from scipy.optimize import least_squares
lo=pd.read_csv('regimen_bajo.csv'); hi=pd.read_csv('regimen_alto.csv'); d=pd.concat([lo,hi])
x=d.x.values;y=d.y.values;z=d.z.values
zx=pd.read_csv('zona_x.csv').x.values
def model(p,x,kind):
    c=p[0]; f=c+0j; i=1
    n=(len(p)-1)//{'D':2,'CC':3,'HN':4}[kind]
    for k in range(n):
        if kind=='D': a,lt=p[i:i+2]; f=f+a/(1+1j*x*np.exp(lt)); i+=2
        if kind=='CC': a,lt,al=p[i:i+3]; f=f+a/(1+(1j*x*np.exp(lt))**al); i+=3
        if kind=='HN': a,lt,al,be=p[i:i+4]; f=f+a/(1+(1j*x*np.exp(lt))**al)**be; i+=4
    return f
def fit(kind,n,ns=300):
    def res(p):
        f=model(p,x,kind); return np.r_[(f.real-y)/np.abs(y),(f.imag-z)/np.abs(z)]
    best=None
    per={'D':2,'CC':3,'HN':4}[kind]
    lb=[-np.inf]+([-np.inf,-20]+([0.05] if kind!='D' else [])+([0.05] if kind=='HN' else []))*n
    ub=[np.inf]+([np.inf,20]+([1] if kind!='D' else [])+([1.5] if kind=='HN' else []))*n
    for s in range(ns):
        rng=np.random.default_rng(s)
        p0=[1.2]
        for k in range(n):
            p0+= [rng.normal(0,1),rng.uniform(-10,4)]+([rng.uniform(0.5,1)] if kind!='D' else [])+([rng.uniform(0.5,1)] if kind=='HN' else [])
        try: r=least_squares(res,p0,bounds=(lb,ub))
        except Exception as e: continue
        if best is None or r.cost<best.cost: best=r
    r=best.fun; N=len(x)
    print(kind,n,np.round(best.x,4),'rms',np.sqrt(np.mean(r**2)),'ylo',np.sqrt(np.mean(r[:40]**2)),'yhi',np.sqrt(np.mean(r[40:80]**2)),'zlo',np.sqrt(np.mean(r[80:120]**2)),'zhi',np.sqrt(np.mean(r[120:]**2)))
    print('  pred',np.round(model(best.x,zx,kind).real,4))
    return best
import sys
for kind,n in [tuple([sys.argv[1],int(sys.argv[2])])]:
    b=fit(kind,n,int(sys.argv[3]))
    np.save(f'w/p_{kind}{n}.npy',b.x)
