import numpy as np, pandas as pd
from scipy import stats, optimize, special
u=pd.read_csv('../muestra_u.csv').u.values; v=pd.read_csv('../muestra_v.csv').v.values
def nllU(k): return -np.sum(stats.gamma.logpdf(u,k,scale=1/k))
r=optimize.minimize_scalar(nllU,bounds=(2,200),method='bounded'); kU=r.x
print('kU',kU, r.fun)
for k in [15,18,20,22,25,30]: print(k, nllU(k)-r.fun)
# lognormal U with mean1
def nllUl(s): return -np.sum(stats.lognorm.logpdf(u,s,scale=np.exp(-s*s/2)))
r2=optimize.minimize_scalar(nllUl,bounds=(0.01,1),method='bounded'); print('lnU',r2.x,r2.fun)
def compdist(fam,m,c):
    if fam=='gamma': k=1/c**2; return stats.gamma(k,scale=m/k)
    if fam=='lognorm': s=np.sqrt(np.log(1+c*c)); return stats.lognorm(s,scale=m*np.exp(-s*s/2))
    if fam=='norm': return stats.norm(m,m*c)
def nllV(th,fam,common=True):
    p,a=th[0],th[1]
    if not(0<p<1 and 0<a<1): return 1e9
    b=(1-(1-p)*a)/p
    c1=th[2]; c2=th[2] if common else th[3]
    if c1<=0 or c2<=0: return 1e9
    f=(1-p)*compdist(fam,a,c1).pdf(v)+p*compdist(fam,b,c2).pdf(v)
    return -np.sum(np.log(f+1e-300))
for fam in ['gamma','lognorm','norm']:
    r=optimize.minimize(nllV,[0.2,0.74,0.06],args=(fam,True),method='Nelder-Mead',options={'xatol':1e-8,'fatol':1e-8,'maxiter':5000})
    r2=optimize.minimize(nllV,[0.2,0.74,0.06,0.06],args=(fam,False),method='Nelder-Mead',options={'xatol':1e-8,'fatol':1e-8,'maxiter':5000})
    p,a,c=r.x; b=(1-(1-p)*a)/p
    print(fam,'common',r.x,b,r.fun,' sep',r2.x,(1-(1-r2.x[0])*r2.x[1])/r2.x[0],r2.fun)
