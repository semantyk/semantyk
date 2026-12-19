import pandas as pd, numpy as np
from scipy.optimize import minimize
L,U,N,*_=pd.read_pickle('feats.pkl')
sL,sU,sN_,sl,su,sn=pd.read_pickle('stack.pkl')
def fit1(a,b):
    X=np.r_[a,b]; y=np.r_[np.ones(len(a)),np.zeros(len(b))]; w=np.r_[np.full(len(a),.5/len(a)),np.full(len(b),.5/len(b))]*len(X)
    f=lambda t: (w*(np.logaddexp(0,t[0]*X+t[1])-y*(t[0]*X+t[1]))).sum()
    return minimize(f,[1,0]).x
t=fit1(sL,sU); print(t)
lr=t[0]*sU+t[1]
qs=np.quantile(np.r_[sL,sU],np.linspace(0,1,11))
for i in range(10):
    a,b=qs[i],qs[i+1]; nl=((sL>=a)&(sL<b)).mean(); nu=((sU>=a)&(sU<b)).mean(); print(f'{a:6.2f} L {nl:.3f} U {nu:.3f} U/L {nu/nl:.3f}')
for pi in [0.36,0.38,0.40,0.42]:
    p=np.clip(pi*np.exp(lr),0,1)
    o=np.argsort(-p); cs=np.cumsum(p[o]); tot=229+p.sum()+3
    f1=2*(229+cs)/(229+np.arange(1,len(p)+1)+tot); k=f1.argmax()
    print(pi,'sum',p.sum().round(0),'best k',k+1,'thr',p[o][k].round(3),'expF1',f1[k].round(4))
pd.to_pickle(lr,'lrU.pkl')
