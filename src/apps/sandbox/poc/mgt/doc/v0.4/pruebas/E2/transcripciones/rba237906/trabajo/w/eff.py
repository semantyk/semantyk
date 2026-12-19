import numpy as np, pandas as pd
from scipy.optimize import minimize
exec(open('w/solve.py').read().split('res={}')[0])
pop=pd.read_csv('poblaciones_objetivo.csv')
W={P:np.array([g[(g.edad==a)&(g.severidad==s)].proporcion.item() for a,s in cells]) for P,g in pop.groupby('poblacion')}
X=np.array([[1,a=='media',a=='mayor',s=='grave'] for a,s in cells],float)
links={'lin':(lambda e:e),'logit':(lambda e:1/(1+np.exp(-e))),'log':(lambda e:np.exp(e)),'probit':None,'cloglog':(lambda e:1-np.exp(-np.exp(e)))}
from scipy.stats import norm
links['probit']=norm.cdf
fits={}
for t in [0,1]:
    A,b,N=system(t)
    def nll(p):
        m=A@p; return -(b*np.log(m)+(N-b)*np.log(N-m)).sum()
    for name,f in links.items():
        best=None
        for th0 in [np.array([0.4,0,0,0]),np.array([-1,0,0,0]),np.array([0,0,0,0])]:
            o=minimize(lambda th: nll(np.clip(f(X@th),1e-9,1-1e-9)),th0,method='Nelder-Mead',options={'maxiter':40000,'xatol':1e-12,'fatol':1e-12})
            if best is None or o.fun<best.fun: best=o
        fits[(name,t)]=(f(X@best.x),best.fun)
for name in links:
    p0,f0=fits[(name,0)];p1,f1=fits[(name,1)]
    print(name,'nll',round(f0,2),round(f1,2),'eff cells',(p1-p0).round(3))
print()
for P in sorted(W):
    print(P,' '.join(f"{name}:{W[P]@(fits[(name,1)][0]-fits[(name,0)][0]):+.4f}" for name in links))
np.save('w/fits.npy',fits,allow_pickle=True)
