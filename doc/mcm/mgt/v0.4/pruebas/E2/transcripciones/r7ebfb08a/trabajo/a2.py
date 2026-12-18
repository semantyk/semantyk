import pandas as pd, numpy as np
from scipy.optimize import minimize
from scipy.stats import norm
p=pd.read_csv('patrones.csv'); f=pd.read_csv('muestras_campo.csv'); z=pd.read_csv('zona_x.csv')
G=np.exp(np.linspace(np.log(0.3),np.log(20000),700)); lw=np.log(G)
def model(c,th,kind):
    if kind=='hill':
        A,K,n=np.exp(th[0]),np.exp(th[1]),np.exp(th[2]); return A*c**n/(c**n+K**n)
    if kind=='mm':
        A,K=np.exp(th[0]),np.exp(th[1]); return A*c/(c+K)
    if kind=='exp':
        A,k,b=np.exp(th[0]),np.exp(th[1]),np.exp(th[2]); return A*(1-np.exp(-(c/k)**b))
    if kind=='gmm':  # A c/(K^b + c^b)^(1/b)
        A,K,b=np.exp(th[0]),np.exp(th[1]),np.exp(th[2]); return A*c/(K**b+c**b)**(1/b)
npar={'hill':3,'mm':2,'exp':3,'gmm':3}
def nll(par,kind,ret=False):
    k=npar[kind]; th=par[:k]; sN=np.exp(par[k]); sM=np.exp(par[k+1])
    # patterns
    mp=model(p.c_patron.values,th,kind)
    L=-norm.logpdf(p.lectura_M.values,mp,sM*mp).sum()-norm.logpdf(p.lectura_N.values,p.c_patron.values,sN).sum()
    mg=model(G,th,kind)
    # prior: flat in log c (density in log space) over grid
    def ll(M,N):
        return norm.logpdf(M[:,None],mg[None,:],sM*mg[None,:])+norm.logpdf(N[:,None],G[None,:],sN)
    lf=ll(f.lectura_M.values,f.lectura_N.values)
    from scipy.special import logsumexp
    lp=lf+0  # flat prior over log grid
    L-=(logsumexp(lp,axis=1)-np.log(len(G))).sum()
    if ret: return th,sN,sM,mg
    return L
res={}
init={'mm':[0,np.log(60)],'hill':[0,np.log(60),0],'exp':[0,np.log(60),0],'gmm':[0,np.log(60),0]}
import sys
for kind in sys.argv[1:]:
    x0=np.array(init[kind]+[np.log(6),np.log(0.004)])
    r=minimize(nll,x0,args=(kind,),method='Powell')
    r=minimize(nll,r.x,args=(kind,),method='Nelder-Mead',options={'maxiter':6000,'xatol':1e-7,'fatol':1e-7})
    res[kind]=r.x; print(kind,r.fun,np.round(np.exp(r.x),5))
np.save('res_'+'_'.join(sys.argv[1:])+'.npy',res,allow_pickle=True)
