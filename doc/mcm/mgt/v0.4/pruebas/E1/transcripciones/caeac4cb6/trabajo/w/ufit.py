import numpy as np,pandas as pd
from scipy import stats,optimize
from scipy.special import gamma as G
u=pd.read_csv('../muestra_u.csv').u.values
# mean fixed 1, fit dispersion
def ll_g(k): return stats.gamma.logpdf(u,k,scale=1/k).sum()
def ll_ln(s): return stats.lognorm.logpdf(u,s,scale=np.exp(-s*s/2)).sum()
def ll_n(sd): return stats.norm.logpdf(u,1,sd).sum()
def ll_w(c): return stats.weibull_min.logpdf(u,c,scale=1/G(1+1/c)).sum()
def ll_ig(lam): return stats.invgauss.logpdf(u,1/lam,scale=lam).sum()  # mean 1, shape lam
for name,f,x0,bnd in [('gamma',ll_g,20,(2,200)),('lognorm',ll_ln,0.2,(0.05,0.6)),('norm',ll_n,0.2,(0.05,0.5)),('weib',ll_w,5,(1,20)),('invgauss',ll_ig,20,(2,200))]:
    r=optimize.minimize_scalar(lambda x:-f(x),bounds=bnd,method='bounded')
    print(name,r.x,-r.fun)
for k in [16,18,20,22,25,28]: print('gamma k',k,ll_g(k)-ll_g(22.5))
