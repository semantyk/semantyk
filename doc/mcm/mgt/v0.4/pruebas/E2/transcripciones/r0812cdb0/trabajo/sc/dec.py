import pandas as pd,numpy as np
from scipy.optimize import minimize
from scipy.stats import gamma
d=pd.read_csv('/tmp/e2/r0812cdb0/temprana.csv')
inc=d.nuevos.values.astype(float); y=d.activos.values.astype(float)
n=len(inc)
def surv(D,k,smax=80):
    s=np.arange(smax)
    # entered during day (uniform in day), observed at end of day: survival at s+0.5 approx
    return gamma.sf(s+0.5,k,scale=D/k)
def pred(p):
    D,k=np.exp(p); S=surv(D,k)
    out=np.array([sum(inc[t-s]*S[s] for s in range(t+1)) for t in range(n)])
    return out
def nll(p):
    m=pred(p); return np.sum((y-m)**2/np.maximum(m,1))
best=None
for k0 in [0.5,1,2,5,10,30]:
    r=minimize(nll,np.log([6,k0]),method='Nelder-Mead')
    print(k0,np.exp(r.x),r.fun)
    if best is None or r.fun<best.fun: best=r
for k in [1,2,3,5,10,50,200]:
    r=minimize(lambda q:nll([q[0],np.log(k)]),[np.log(6)],method='Nelder-Mead')
    print('k',k,np.exp(r.x),r.fun)
