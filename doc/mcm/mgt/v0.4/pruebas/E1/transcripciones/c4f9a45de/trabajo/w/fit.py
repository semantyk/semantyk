import numpy as np, pandas as pd, sys, json, time
from scipy import stats, optimize
from model import y, ylow
u=pd.read_csv('../muestra_u.csv').u.values; v=pd.read_csv('../muestra_v.csv').v.values
hi=pd.read_csv('../regimen_alto.csv'); lo=pd.read_csv('../regimen_bajo.csv')
zx=pd.read_csv('../zona_x.csv').rho.values
def th_of(phi):
    lk,lp,la,l1,l2=phi
    return (np.exp(lk),1/(1+np.exp(-lp)),np.exp(la),np.exp(l1),np.exp(l2))
def nll_samples(phi):
    kU,p,a,k1,k2=th_of(phi)
    if p*a>=1: return 1e9
    b=(1-p*a)/(1-p)
    l=stats.gamma.logpdf(u,kU,scale=1/kU).sum()
    f=p*stats.gamma.pdf(v,k1,scale=a/k1)+(1-p)*stats.gamma.pdf(v,k2,scale=b/k2)
    return -(l+np.log(f).sum())
SE_HI=np.array([0.004,0.004,0.005,0.005]); SE_LO=0.3
def regime_vec(phi):
    th=th_of(phi)
    r=[np.log(y(th,rh)) for rh in hi.rho]
    r.append(np.log(ylow(th,0.15)))
    return np.array(r)
obs=np.concatenate([np.log(hi.y.values),[np.log(lo.y.values[-1])]])
sig=np.concatenate([SE_HI,[SE_LO]])
def mid_vec(phi):
    th=th_of(phi); return np.array([np.log(y(th,r,0.004)+0.001) for r in zx])
if __name__=='__main__':
    phi0=np.array(json.loads(sys.argv[1])) if len(sys.argv)>1 else np.array([np.log(20.5),np.log(0.8195/0.1805),np.log(0.7639),np.log(278),np.log(278)])
    t=time.time()
    r0=regime_vec(phi0)
    eps=np.array([0.02,0.05,0.005,0.1,0.1])
    J=np.zeros((5,5))
    for i in range(5):
        d=np.zeros(5); d[i]=eps[i]
        J[:,i]=(regime_vec(phi0+d)-r0)/eps[i]
    print('time',time.time()-t, file=sys.stderr)
    def tot(phi):
        rr=r0+J@(phi-phi0)
        return nll_samples(phi)+0.5*(((rr-obs)/sig)**2).sum()
    res=optimize.minimize(tot,phi0,method='Nelder-Mead',options={'maxiter':20000,'xatol':1e-7,'fatol':1e-8})
    res=optimize.minimize(tot,res.x,method='BFGS')
    phi=res.x
    print(json.dumps({'phi0':phi0.tolist(),'r0':r0.tolist(),'J':J.tolist(),'phi':phi.tolist(),'th':th_of(phi),'resid0':((r0-obs)/sig).tolist(),'resid_pred':(((r0+J@(phi-phi0))-obs)/sig).tolist(),'Hinv':res.hess_inv.tolist()}))
