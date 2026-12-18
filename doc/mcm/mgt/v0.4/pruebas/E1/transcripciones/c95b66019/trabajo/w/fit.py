import numpy as np, pandas as pd
from scipy import stats, optimize
u=pd.read_csv('../muestra_u.csv').u.values; v=pd.read_csv('../muestra_v.csv').v.values
# U gamma mean 1
nll=lambda k: -stats.gamma(k,0,1/k).logpdf(u).sum()
r=optimize.minimize_scalar(nll,bounds=(5,80),method='bounded'); print('k',r.x, nll(r.x))
for k in [15,18,20,21,25,30]: print(k, nll(k)-r.fun)
# V lognormal mixture, mean 1: params p, mu1,s1,s2 ; m2 determined
def unpack(t):
    p=1/(1+np.exp(-t[0])); mu1,ls1,ls2=t[1],t[2],t[3]; s1,s2=np.exp(ls1),np.exp(ls2)
    m1=np.exp(mu1+s1**2/2); m2=(1-(1-p)*m1)/p
    if m2<=0: return None
    mu2=np.log(m2)-s2**2/2
    return p,mu1,s1,mu2,s2
def nllv(t):
    q=unpack(t)
    if q is None: return 1e9
    p,mu1,s1,mu2,s2=q
    f=(1-p)*stats.lognorm(s1,0,np.exp(mu1)).pdf(v)+p*stats.lognorm(s2,0,np.exp(mu2)).pdf(v)
    return -np.log(f).sum()
r=optimize.minimize(nllv,[np.log(.2/.8),np.log(.764),np.log(.06),np.log(.06)],method='Nelder-Mead',options={'xatol':1e-8,'fatol':1e-10,'maxiter':5000})
q=unpack(r.x); print(q, r.fun, 'm1',np.exp(q[1]+q[2]**2/2),'m2',np.exp(q[3]+q[4]**2/2))
# unconstrained
def nllv2(t):
    p=1/(1+np.exp(-t[0]))
    f=(1-p)*stats.lognorm(np.exp(t[2]),0,np.exp(t[1])).pdf(v)+p*stats.lognorm(np.exp(t[4]),0,np.exp(t[3])).pdf(v)
    return -np.log(f).sum()
r2=optimize.minimize(nllv2,[np.log(.2/.8),np.log(.764),np.log(.06),np.log(2.07),np.log(.06)],method='Nelder-Mead',options={'maxiter':5000})
print('unconstrained',r2.fun, 1/(1+np.exp(-r2.x[0])), np.exp(r2.x[1:]))
