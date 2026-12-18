import pandas as pd,numpy as np
from scipy import stats, optimize
v=pd.read_csv('muestra_v.csv').v.values
u=pd.read_csv('muestra_u.csv').u.values
lo=v[v<1.5]; hi=v[v>1.5]
for fam in ['gamma','lognorm','norm']:
  for d,x in [('lo',lo),('hi',hi)]:
    if fam=='gamma': p=stats.gamma.fit(x,floc=0); print(fam,d,'k',p[0],'mean',p[0]*p[2], stats.kstest(x,stats.gamma.cdf,args=p).pvalue)
    if fam=='lognorm': p=stats.lognorm.fit(x,floc=0); print(fam,d,'s',p[0],'med',p[2],stats.kstest(x,stats.lognorm.cdf,args=p).pvalue)
    if fam=='norm': p=stats.norm.fit(x); print(fam,d,p,stats.kstest(x,stats.norm.cdf,args=p).pvalue)
print('p',len(lo)/200)
# constrained gamma with mean 1 for U
def nll(k): return -np.sum(stats.gamma.logpdf(u,k,scale=1/k))
r=optimize.minimize_scalar(nll,bounds=(5,100),method='bounded'); print('U k mean1',r.x)
# profile likelihood range
for k in [15,18,20,22,25,28,32]: print(k,nll(k)-r.fun)
print('hi cv',hi.std()/hi.mean(),'lo cv',lo.std()/lo.mean())
