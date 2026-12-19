import pandas as pd, numpy as np
from scipy.optimize import minimize
L,U,N,XL,XU,XN,names=pd.read_pickle('feats.pkl')
FL,FU,FN,rp=pd.read_pickle('cf.pkl')
def tr(X,F):
    return np.column_stack([np.log1p(X[:,0]),np.log1p(X[:,1]),np.log1p(X[:,2]),np.log1p(X[:,3]),np.log1p(X[:,4]),np.log1p(X[:,5]),F[:,0],F[:,1],
                            np.log1p(X[:,0])*F[:,0]])
AL,AU,AN=tr(XL,FL),tr(XU,FU),tr(XN,FN)
mu=np.vstack([AL,AU,AN]).mean(0); sd=np.vstack([AL,AU,AN]).std(0)+1e-9
AL,AU,AN=[(A-mu)/sd for A in (AL,AU,AN)]
def fit(P,Q,lam=1.0):
    X=np.vstack([P,Q]); y=np.r_[np.ones(len(P)),np.zeros(len(Q))]
    w=np.r_[np.full(len(P),0.5/len(P)),np.full(len(Q),0.5/len(Q))]*len(X)
    X1=np.column_stack([X,np.ones(len(X))])
    def f(b):
        z=X1@b; l=np.logaddexp(0,z)-y*z
        g=X1.T@(w*(1/(1+np.exp(-z))-y))
        return (w*l).sum()+lam*b[:-1]@b[:-1]/2, g+lam*np.r_[b[:-1],0]
    b=minimize(f,np.zeros(X1.shape[1]),jac=True,method='L-BFGS-B').x
    return b
def score(b,A): return np.column_stack([A,np.ones(len(A))])@b
# cross-fit scores to avoid overfit on L
rng=np.random.default_rng(1); K=5
fl=rng.integers(0,K,len(AL)); fu=rng.integers(0,K,len(AU))
sL=np.zeros(len(AL)); sU=np.zeros(len(AU))
for k in range(K):
    b=fit(AL[fl!=k],AU[fu!=k]); sL[fl==k]=score(b,AL[fl==k]); sU[fu==k]=score(b,AU[fu==k])
print('coef full',np.round(fit(AL,AU),2))
# density ratio with balanced weights: logit = log(pT/pU) ; posterior = pi*exp(logit)
qs=np.quantile(np.r_[sL,sU],np.linspace(0,1,21))
for i in range(20):
    a,b2=qs[i],qs[i+1]
    nl=((sL>=a)&(sL<b2)).mean(); nu=((sU>=a)&(sU<b2)).mean()
    print(f'{a:6.2f} {b2:6.2f} L {nl:.3f} U {nu:.3f} ratio U/L {nu/max(nl,1e-9):.3f}')
pd.to_pickle((sL,sU,AL,AU,AN),'scores.pkl')
