import numpy as np, pandas as pd
from scipy import stats, optimize
u=pd.read_csv('../muestra_u.csv').u.values; v=pd.read_csv('../muestra_v.csv').v.values
for name,d in [('norm',stats.norm),('gamma',stats.gamma),('lognorm',stats.lognorm),('weib',stats.weibull_min)]:
    if name=='norm': par=d.fit(u)
    else: par=d.fit(u,floc=0)
    ll=d.logpdf(u,*par).sum(); print(name,par,ll, d.mean(*par), d.std(*par))
# constrained gamma mean 1
f=lambda k: -stats.gamma.logpdf(u,k,scale=1/k).sum()
r=optimize.minimize_scalar(f,bounds=(5,80),method='bounded'); print('gamma mean1 k',r.x,-r.fun)
lo=v[v<1.4]; hi=v[v>1.4]
print('p',len(hi)/len(v))
for comp,x in (('lo',lo),('hi',hi)):
    for name,d in [('norm',stats.norm),('gamma',stats.gamma),('lognorm',stats.lognorm)]:
        par=d.fit(x) if name=='norm' else d.fit(x,floc=0)
        print(comp,name,par,d.logpdf(x,*par).sum(),d.mean(*par),d.std(*par)/d.mean(*par))
    print(comp,'min-loc?',x.min(),stats.skew(x),stats.kurtosis(x))
