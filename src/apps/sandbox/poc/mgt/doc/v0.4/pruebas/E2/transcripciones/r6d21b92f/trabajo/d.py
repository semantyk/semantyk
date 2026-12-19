import numpy as np
from scipy.optimize import minimize
z=np.load('feat.npz'); F,in1,in2,inc=z['F'],z['in1'],z['in2'],z['inc']
def fit(X,y,l2=1e-2):
    mu,sd=X.mean(0),X.std(0)+1e-9; Z=(X-mu)/sd; Z=np.c_[np.ones(len(Z)),Z]
    def L(w):
        s=Z@w; p=1/(1+np.exp(-s)); return -(y*np.log(p+1e-12)+(1-y)*np.log(1-p+1e-12)).sum()+l2*(w[1:]**2).sum(), Z.T@(p-y)+2*l2*np.r_[0,w[1:]]
    w=minimize(L,np.zeros(Z.shape[1]),jac=True,method='L-BFGS-B').x
    return lambda X: 1/(1+np.exp(-(np.c_[np.ones(len(X)),(X-mu)/sd]@w))), w
# expand features with squares of cos
def feats(F,cols): 
    X=F[:,cols]; return np.c_[X, F[:,4:6]**2, F[:,4]*F[:,5]]
for cols,nm in [([0,1,2,3,4,5,6,7,8,9],'all'),([0,2,4,6,8],'v1only'),([1,3,5,7,9],'v2only')]:
    m=in2; X=feats(F,cols)[m]; y=in1[m].astype(float)
    # cross-val g
    rng=np.random.default_rng(1); fo=rng.integers(0,5,m.sum()); g=np.zeros(m.sum())
    for k in range(5):
        pr,_=fit(X[fo!=k],y[fo!=k]); g[fo==k]=pr(X[fo==k])
    c=g[y==1].mean(); 
    w=np.clip((1-c)/c*g/(1-g),0,1); wu=w[y==0]
    ll=-(y*np.log(g)+(1-y)*np.log(1-g)).mean()
    print(nm,'c',round(c,3),'ll',round(ll,4),'est true in 2only',round(wu.sum(),1),'r1 est',round(1101/(1101+wu.sum()),3))
