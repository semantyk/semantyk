import numpy as np
from scipy.optimize import minimize
f=np.load('f.npz'); XP,XU,XN=f['XP'],f['XU'],f['XN']
def tf(X): return np.column_stack([np.log1p(X[:,:5]),X[:,5:]])
def fitlr(Xa,ya,l2=1e-2):
    mu=Xa.mean(0); sd=Xa.std(0)+1e-9; Z=(Xa-mu)/sd; Z=np.column_stack([Z,np.ones(len(Z))])
    def obj(w):
        s=Z@w; l=np.logaddexp(0,-s)*ya+np.logaddexp(0,s)*(1-ya)
        p=1/(1+np.exp(-s)); g=Z.T@(p-ya)
        return l.sum()+l2*(w[:-1]**2).sum(), g+np.r_[2*l2*w[:-1],0]
    w=minimize(obj,np.zeros(Z.shape[1]),jac=True,method='L-BFGS-B').x
    return lambda X: np.column_stack([(X-mu)/sd,np.ones(len(X))])@w
for nm,XO in [('U',XU),('N',XN)]:
    Xa=np.vstack([tf(XP),tf(XO)]); ya=np.r_[np.ones(len(XP)),np.zeros(len(XO))]
    # 5-fold CV for P scores
    rng=np.random.default_rng(0); fold=rng.integers(0,5,len(ya)); s=np.zeros(len(ya))
    for k in range(5):
        m=fold!=k; sc=fitlr(Xa[m],ya[m]); s[~m]=sc(Xa[~m])
    # density ratio r = f_P/f_O = odds * nO/nP
    r=np.exp(s)*len(XO)/len(XP)
    rO=r[ya==0]; rP=r[ya==1]
    from math import isnan
    auc=(rP[:,None]>rO[None,:]).mean()
    print(nm,'auc',round(auc,3),'quantiles rO',np.quantile(rO,[.1,.25,.5,.75,.9,.99]).round(2),'rP',np.quantile(rP,[.1,.5,.9]).round(2))
    np.save('s_'+nm+'.npy',rO)
