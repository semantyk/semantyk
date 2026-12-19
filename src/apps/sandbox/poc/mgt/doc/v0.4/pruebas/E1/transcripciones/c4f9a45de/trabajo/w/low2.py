import numpy as np, pandas as pd
from scipy import stats, integrate
from low import Epos, Mix
u=pd.read_csv('../muestra_u.csv').u.values
p,a,b,c=0.8195,0.7639,2.0718,0.06
k=1/c**2
V=Mix([(p,stats.gamma(k,scale=a/k)),(1-p,stats.gamma(k,scale=b/k))])
def show(name,U):
    ll=U.logpdf(u).sum()
    print(f'{name:14s} ll={ll:7.2f} mean={U.mean():.4f} var={U.var():.4f}',[f'{Epos(U.cdf,V,r):.3e}' for r in [0.11,0.15,0.3,0.4]],flush=True)
for kk in [18,20,21.26,22.5,25]:
    show(f'gamma{kk}',stats.gamma(kk,scale=1/kk))
g=stats.gengamma.fit(u,floc=0); print('gengamma fit',g)
show('gengammaML',stats.gengamma(*g))
show('beta ML',stats.beta(*stats.beta.fit(u)))
show('weibull',stats.weibull_min(*stats.weibull_min.fit(u,floc=0)))
show('lognorm',stats.lognorm(*stats.lognorm.fit(u,floc=0)))
