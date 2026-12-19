import numpy as np, pandas as pd
from scipy.optimize import least_squares
exec(open('work/a.py').read().split('for t in [0,1]:')[0])
from scipy.special import expit, logit
def design(kind):
    # params: intercept, media, mayor, grave
    X=np.array([[1,a=='media',a=='mayor',s=='grave'] for a,s in S],float)
    return X
X=design(0)
out={}
for kind in ['logit','lin','probit','log']:
  for t in [0,1]:
    A,b=sys(t)
    def p(th):
        z=X@th
        if kind=='logit': return expit(z)
        if kind=='lin': return z
        if kind=='log': return np.exp(z)
        from scipy.stats import norm; return norm.cdf(z)
    def res(th):
        pp=np.clip(p(th),1e-6,1-1e-6); m=A@pp; v=A@(pp*(1-pp))
        return (m-b)/np.sqrt(v)
    th0={'logit':[0,0,-1,-1],'lin':[.5,0,-.2,-.2],'log':[-.7,0,-.5,-.5],'probit':[0,0,-.5,-.5]}[kind]
    r=least_squares(res,th0)
    print(kind,t,'chi2',round((r.fun**2).sum(),3),'p',np.round(p(r.x),4))
    out[(kind,t)]=p(r.x)
  W={P:np.array([pop[(pop.poblacion==P)&(pop.edad==a)&(pop.severidad==s)].proporcion.iloc[0] for a,s in S]) for P in sorted(pop.poblacion.unique())}
  print(kind,{P:round(float(w@(out[(kind,1)]-out[(kind,0)])),4) for P,w in W.items()})
