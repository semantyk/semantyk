import numpy as np, pandas as pd, sys, json, time
from scipy import stats, optimize, special
from grid import mean_wait
from low import Epos, Mix
u=pd.read_csv('../muestra_u.csv').u.values; v=pd.read_csv('../muestra_v.csv').v.values
hi=pd.read_csv('../regimen_alto.csv'); lo=pd.read_csv('../regimen_bajo.csv')
zx=pd.read_csv('../zona_x.csv').rho.values
def th_of(phi):
    la_,lc,lp,la,l1,l2=phi
    return (np.exp(la_),np.exp(lc),1/(1+np.exp(-lp)),np.exp(la),np.exp(l1),np.exp(l2))
def Udist(A,c):
    sc=np.exp(special.gammaln(A)-special.gammaln(A+1/c))
    return stats.gengamma(A,c,scale=sc)
def make(th):
    A,c,p,a,k1,k2=th; b=(1-p*a)/(1-p)
    U=Udist(A,c); V1=stats.gamma(k1,scale=a/k1); V2=stats.gamma(k2,scale=b/k2)
    return U,V1,V2,p
def ygrid(th,rho,h=0.01):
    U,V1,V2,p=make(th)
    Vcdf=lambda x: p*V1.cdf(x)+(1-p)*V2.cdf(x)
    Uq=(U.ppf(1e-15),U.ppf(1-1e-15)); Vq=(V1.ppf(1e-15),V2.ppf(1-1e-15))
    return mean_wait(U.cdf,Uq,Vcdf,Vq,rho,h,tol=1e-11)[0]
def ylow(th,rho):
    U,V1,V2,p=make(th); return Epos(U.cdf,Mix([(p,V1),(1-p,V2)]),rho)
def nll_samples(phi):
    A,c,p,a,k1,k2=th_of(phi)
    if p*a>=1: return 1e9
    b=(1-p*a)/(1-p)
    l=Udist(A,c).logpdf(u).sum()
    f=p*stats.gamma.pdf(v,k1,scale=a/k1)+(1-p)*stats.gamma.pdf(v,k2,scale=b/k2)
    return -(l+np.log(f).sum())
SE_HI=np.array([0.004,0.004,0.005,0.005]); SE_LO=0.3
obs=np.concatenate([np.log(hi.y.values),[np.log(lo.y.values[-1])]])
sig=np.concatenate([SE_HI,[SE_LO]])
def regime_vec(phi):
    th=th_of(phi); return np.array([np.log(ygrid(th,r)) for r in hi.rho]+[np.log(ylow(th,0.15))])
def mid_vec(phi):
    th=th_of(phi); return np.array([np.log(ygrid(th,r,0.004)+0.001) for r in zx])
if __name__=='__main__':
    phi0=np.array(json.loads(sys.argv[1]))
    r0=regime_vec(phi0)
    eps=np.array([0.05,0.03,0.05,0.005,0.1,0.1])
    J=np.zeros((5,6))
    for i in range(6):
        d=np.zeros(6); d[i]=eps[i]; J[:,i]=(regime_vec(phi0+d)-r0)/eps[i]
    def tot(phi):
        rr=r0+J@(phi-phi0); return nll_samples(phi)+0.5*(((rr-obs)/sig)**2).sum()
    # trust region: penalize big moves
    res=optimize.minimize(lambda ph: tot(ph)+0.5*(((ph-phi0)/np.array([0.5,0.3,0.5,0.05,1,1]))**2).sum(),phi0,method='Nelder-Mead',options={'maxiter':40000,'xatol':1e-7,'fatol':1e-8})
    phi=res.x
    print(json.dumps({'phi0':phi0.tolist(),'r0':r0.tolist(),'J':J.tolist(),'phi':phi.tolist(),'th':th_of(phi),'resid0':((r0-obs)/sig).tolist(),'nll0':float(nll_samples(phi0)),'tot0':float(tot(phi0)),'tot':float(tot(phi)),'resid_pred':(((r0+J@(phi-phi0))-obs)/sig).tolist()}))
