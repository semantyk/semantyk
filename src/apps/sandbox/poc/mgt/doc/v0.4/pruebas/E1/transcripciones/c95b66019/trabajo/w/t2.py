import numpy as np, pandas as pd
from scipy import stats, integrate
u=pd.read_csv('../muestra_u.csv').u.values; v=pd.read_csv('../muestra_v.csv').v.values
cands={}
cands['norm']=stats.norm(*stats.norm.fit(u))
a,l,s=stats.gamma.fit(u,floc=0); cands['gamma']=stats.gamma(a,0,s)
sh,l,s=stats.lognorm.fit(u,floc=0); cands['lognorm']=stats.lognorm(sh,0,s)
c,l,s=stats.weibull_min.fit(u,floc=0); cands['weib']=stats.weibull_min(c,0,s)
a,b,l,s=stats.beta.fit(u); cands['beta']=stats.beta(a,b,l,s)
for k,d in cands.items():
    print(k, d.args, d.mean(), d.std(), d.logpdf(u).sum(), stats.kstest(u,d.cdf).pvalue)
# V high comp
hi=v[v>1.4]; lo=v[v<1.4]
print('lo',stats.norm.fit(lo), stats.lognorm.fit(lo,floc=0)[0], 'hi',stats.norm.fit(hi),stats.lognorm.fit(hi,floc=0)[0])
p=len(hi)/len(v)
Vhi=stats.lognorm(*stats.lognorm.fit(hi,floc=0))
for k,d in cands.items():
    out=[]
    for r in [0.11,0.15,0.3]:
        # E[(V-U/r)^+] = p * int f_U(x) E[(Vhi - x/r)^+] dx
        g=lambda x: d.pdf(x)*integrate.quad(lambda w: Vhi.pdf(w)*(w-x/r), x/r, 4)[0]
        val=p*integrate.quad(g,0,r*3,limit=200)[0]
        out.append(val)
    print(k,out)
