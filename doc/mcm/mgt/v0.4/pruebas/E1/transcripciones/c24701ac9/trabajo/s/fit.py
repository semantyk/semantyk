import pandas as pd,numpy as np
from scipy import stats
u=pd.read_csv('muestra_u.csv').u.values
for name,d,kw in [('gamma',stats.gamma,dict(floc=0)),('lognorm',stats.lognorm,dict(floc=0)),('weibull',stats.weibull_min,dict(floc=0)),('norm',stats.norm,{}),('invgauss',stats.invgauss,dict(floc=0)),('gamma3',stats.gamma,{}),('beta',stats.beta,{})]:
    try:
        p=d.fit(u,**kw); ll=np.sum(d.logpdf(u,*p))
        print(name,np.round(p,4),round(ll,2),'mean',d.mean(*p),'P<.3',d.cdf(0.3,*p),'P<.35',d.cdf(0.35,*p),'P<.25',d.cdf(0.25,*p), stats.kstest(u,d.cdf,args=p).pvalue)
    except Exception as e: print(name,e)
