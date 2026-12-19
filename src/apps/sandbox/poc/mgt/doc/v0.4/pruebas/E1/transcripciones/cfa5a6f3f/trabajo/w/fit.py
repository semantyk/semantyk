import numpy as np,pandas as pd,scipy.stats as st
u=pd.read_csv('../muestra_u.csv').u.values; v=pd.read_csv('../muestra_v.csv').v.values
for name,d in [('norm',st.norm),('gamma',st.gamma),('lognorm',st.lognorm),('weibull',st.weibull_min),('invgauss',st.invgauss)]:
    try:
        if name in('norm',): p=d.fit(u)
        else: p=d.fit(u,floc=0)
        ll=d.logpdf(u,*p).sum(); dd=d(*p)
        print(name,np.round(p,4),round(ll,3),'mean',round(dd.mean(),4),'sd',round(dd.std(),4),'ks',round(st.kstest(u,dd.cdf).pvalue,3))
    except Exception as e: print(name,e)
lo=v[v<1.4];hi=v[v>=1.4]
for comp in (lo,hi):
  for name,d in [('norm',st.norm),('gamma',st.gamma),('lognorm',st.lognorm)]:
    p=d.fit(comp) if name=='norm' else d.fit(comp,floc=0)
    print(name,np.round(p,4),round(d.logpdf(comp,*p).sum(),3))
  # shifted fits
  for name,d in [('gamma3',st.gamma),('lognorm3',st.lognorm)]:
    p=d.fit(comp); print(name,np.round(p,4),round(d.logpdf(comp,*p).sum(),3))
