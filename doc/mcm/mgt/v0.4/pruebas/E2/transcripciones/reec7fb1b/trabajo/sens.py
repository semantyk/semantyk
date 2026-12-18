import numpy as np, pandas as pd
from scipy.optimize import minimize
from scipy.stats import norm
exec(open('common.py').read())
links={'logit':(lambda x:1/(1+np.exp(-x)),0.0),'probit':(norm.cdf,0.0),'ident':(lambda x:np.clip(x,1e-6,1-1e-6),0.3),'log':(lambda x:np.exp(np.minimum(x,-1e-6)),-1.0),'cloglog':(lambda x:1-np.exp(-np.exp(x)),0.0)}
out={}
for name,(f,init) in links.items():
    taus=[]
    ps=[]
    for t in [0,1]:
        obs=getobs(t)
        def p_of(th):
            mu,a2,a3,s2=th
            return f(np.array([mu+{'joven':0,'media':a2,'mayor':a3}[a]+{'leve':0,'grave':s2}[s] for a,s in cells]))
        def nll(th):
            p=p_of(th); ll=0
            for w,N,R in obs:
                q=np.clip(w@p/N,1e-9,1-1e-9); ll+=R*np.log(q)+(N-R)*np.log(1-q)
            return -ll
        best=None
        for _ in range(20):
            x0=np.array([init,0,0,0])+np.random.randn(4)*0.1
            o=minimize(nll,x0,method='Nelder-Mead',options={'maxiter':20000,'xatol':1e-8,'fatol':1e-8})
            if best is None or o.fun<best.fun: best=o
        ps.append(p_of(best.x)); print(name,t,round(best.fun,2),np.round(p_of(best.x),4))
    out[name]=ps[1]-ps[0]
W=popW()
for name,tau in out.items(): print(name, np.round(W@tau,4))
