import pickle,numpy as np
from scipy.optimize import minimize
X=pickle.load(open('Xcf.pkl','rb'))
groups,F=pickle.load(open('F.pkl','rb'))
def fit(X0,X1,lam=1.0):
    Xa=np.vstack([X0,X1]);mu=Xa.mean(0);sd=Xa.std(0)+1e-9
    Z=(Xa-mu)/sd;Z=np.hstack([Z,np.ones((len(Z),1))]);y=np.r_[np.zeros(len(X0)),np.ones(len(X1))]
    def nll(w):
        s=Z@w;return np.sum(np.logaddexp(0,s)-y*s)+lam*np.sum(w[:-1]**2)
    def g(w):
        s=Z@w;p=1/(1+np.exp(-s));gr=Z.T@(p-y);gr[:-1]+=2*lam*w[:-1];return gr
    w=minimize(nll,np.zeros(Z.shape[1]),jac=g,method='L-BFGS-B').x
    return lambda Q: np.hstack([(Q-mu)/sd,np.ones((len(Q),1))])@w
T=np.vstack([X['both'],X['E1only']]);M=X['E2only']
# cross-fitted logit for E2only and true
import random
def cv_scores(X0,X1,K=5,seed=0):
    r=np.random.RandomState(seed);f0=r.randint(K,size=len(X0));f1=r.randint(K,size=len(X1))
    s0=np.zeros(len(X0));s1=np.zeros(len(X1))
    for k in range(K):
        sc=fit(X0[f0!=k],X1[f1!=k]);s0[f0==k]=sc(X0[f0==k]);s1[f1==k]=sc(X1[f1==k])
    return s0,s1
s0,s1=cv_scores(T,M)
n0,n1=len(T),len(M)
c1=(n0/n1)*np.exp(s1)  # f_mix/f_T at E2only points
c0=(n0/n1)*np.exp(s0)
print('quantiles c on E2only',np.round(np.quantile(c1,[.01,.05,.1,.2,.3,.5]),3))
print('quantiles c on True',np.round(np.quantile(c0,[.01,.05,.1,.2,.3,.5]),3))
# AUC
from scipy.stats import rankdata
r=rankdata(np.r_[s0,s1]);auc=(r[n0:].sum()-n1*(n1+1)/2)/(n0*n1);print('auc',auc)
# pi estimate: mean of c over true points in lowest-c region? use E[ min] approach: pi = mean over True of 1/(... ) 
for q in [.05,.1,.2]:
    th=np.quantile(c0,q);print(q,'pi~',np.mean(c0[c0<=th]), 'frac E2only below',np.mean(c1<=th)/q*n1/n0*0+ (np.sum(c1<=th)/n1)/q)
pickle.dump((s0,s1),open('s.pkl','wb'))
