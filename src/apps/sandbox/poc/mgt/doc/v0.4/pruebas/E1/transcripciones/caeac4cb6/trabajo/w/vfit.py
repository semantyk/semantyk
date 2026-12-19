import numpy as np,pandas as pd
from scipy import stats,optimize
v=pd.read_csv('../muestra_v.csv').v.values
u=pd.read_csv('../muestra_u.csv').u.values
lo=v[v<1.5];hi=v[v>=1.5]
def nll(th,kind='ln'):
    p,b,s1,s2=th
    if not(0<p<0.5 and s1>0 and s2>0): return 1e9
    a=(1-p*b)/(1-p)
    if a<=0: return 1e9
    if kind=='ln':
        l=np.log(1-p)+stats.lognorm.logpdf(lo,s1,scale=a*np.exp(-s1**2/2))
        h=np.log(p)+stats.lognorm.logpdf(hi,s2,scale=b*np.exp(-s2**2/2))
    else:
        l=np.log(1-p)+stats.norm.logpdf(lo,a,s1*a); h=np.log(p)+stats.norm.logpdf(hi,b,s2*b)
    return -(l.sum()+h.sum())
for kind in ['ln','n']:
    r=optimize.minimize(nll,[0.18,2.07,0.06,0.06],args=(kind,),method='Nelder-Mead',options={'xatol':1e-7,'fatol':1e-9,'maxiter':5000})
    p,b,s1,s2=r.x; print(kind,r.x,(1-p*b)/(1-p),r.fun)
    # profile over p
    for pp in [0.17,0.18,0.19,0.2,0.21]:
        rr=optimize.minimize(lambda t: nll([pp,*t],kind),[2.07,0.06,0.06],method='Nelder-Mead')
        print('  p',pp,rr.x,(1-pp*rr.x[0])/(1-pp),rr.fun-r.fun)
print('unconstrained lo',lo.mean(),'hi',hi.mean(), 'lo cv',lo.std(ddof=1)/lo.mean(),'hi cv',hi.std(ddof=1)/hi.mean())
print('skew lo',stats.skew(lo),'hi',stats.skew(hi),'kurt',stats.kurtosis(lo),stats.kurtosis(hi))
print('log-skews',stats.skew(np.log(lo)),stats.skew(np.log(hi)))
