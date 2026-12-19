import numpy as np, pandas as pd
from scipy.optimize import minimize
from scipy.stats import norm
exec(open('/tmp/e2work/a.py').read().split("res={}")[0])
W={pop:np.array([g[(g.edad==a)&(g.severidad==s)].proporcion.item() for a,s in subs]) for pop,g in P.groupby('poblacion')}
links={'logit':(lambda x:1/(1+np.exp(-x)),0.0),'ident':(lambda x:x,0.3),'probit':(norm.cdf,0.0),'log':(lambda x:np.exp(x),-1.2),'cloglog':(lambda x:1-np.exp(-np.exp(x)),-1.)}
fits={}
for name,(inv,x0) in links.items():
    ps=[]
    for t in [0,1]:
        A,b,N=build(t)
        def p_of(th):
            a=th[:3];s=np.r_[0,th[3]]
            return np.array([inv(a[ages.index(x)]+s[sevs.index(y)]) for x,y in subs])
        def nll(th):
            p=np.clip(p_of(th),1e-9,1-1e-9);mu=A@p/N
            return -np.sum(b*np.log(mu)+(N-b)*np.log(1-mu))
        best=None
        for st in range(5):
            o=minimize(nll,np.r_[np.full(3,x0),0]+np.random.default_rng(st).normal(0,0.1,4),method='Nelder-Mead',options={'maxiter':20000,'xatol':1e-10,'fatol':1e-10})
            if best is None or o.fun<best.fun: best=o
        # saturated nll
        m=b/N; sat=-np.sum(b*np.log(m)+(N-b)*np.log(1-m))
        p=p_of(best.x);ps.append(p)
        print(name,t,'dev',round(2*(best.fun-sat),3),np.round(p,4))
    fits[name]=ps[1]-ps[0]
    print(name,'subATE',np.round(fits[name],4))
print('pop '+' '.join(f'{n:>8}' for n in fits))
for k,w in W.items(): print(k,' '.join(f'{w@fits[n]:8.4f}' for n in fits))
