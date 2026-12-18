import numpy as np, pandas as pd
from scipy import stats, integrate
u=pd.read_csv('../muestra_u.csv').u.values; v=pd.read_csv('../muestra_v.csv').v.values
print(stats.shapiro(u), stats.shapiro(np.log(u)))
for name,d in [('norm',stats.norm),('gamma',stats.gamma),('lognorm',stats.lognorm),('weibull',stats.weibull_min),('invgauss',stats.invgauss)]:
    if name in('gamma','lognorm','weibull','invgauss'):
        p=d.fit(u,floc=0)
    else: p=d.fit(u)
    ll=d.logpdf(u,*p).sum()
    print(name,p,ll, d.cdf([0.2,0.26,0.3,0.33,0.36,0.4],*p))
vl=v[v<1.5]; vh=v[v>1.5]
for x in (vl,vh):
  print(stats.shapiro(x), stats.shapiro(np.log(x)), stats.skew(x), x.std()/x.mean())
  for name,d in [('norm',stats.norm),('gamma',stats.gamma),('lognorm',stats.lognorm)]:
    p=d.fit(x) if name=='norm' else d.fit(x,floc=0)
    print(' ',name,d.logpdf(x,*p).sum())
