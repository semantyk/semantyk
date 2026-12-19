import numpy as np, sys
from scipy.optimize import minimize
n=30
iu=np.triu_indices(n,1)
def score(P):
    D=np.sqrt(((P[:,None]-P[None])**2).sum(-1))[iu]
    return min(D.min()/2, P.min(), (1-P).max()*0+ (1-P).min())
def polish(P):
    # vars: x(2n), r
    r0=score(P)
    z0=np.concatenate([P.ravel(),[r0]])
    def f(z): return -z[-1]
    def g(z): return np.concatenate([[0]*0,np.zeros(0)])
    def cons(z):
        X=z[:-1].reshape(n,2); r=z[-1]
        d2=((X[:,None]-X[None])**2).sum(-1)[iu]
        return np.concatenate([d2-4*r*r, (X-r).ravel(), (1-r-X).ravel()])
    def jac(z):
        X=z[:-1].reshape(n,2); r=z[-1]
        m=len(iu[0]); J=np.zeros((m+4*n,2*n+1))
        diff=X[iu[0]]-X[iu[1]]
        rows=np.arange(m)
        J[rows,2*iu[0]]=2*diff[:,0]; J[rows,2*iu[0]+1]=2*diff[:,1]
        J[rows,2*iu[1]]=-2*diff[:,0]; J[rows,2*iu[1]+1]=-2*diff[:,1]
        J[rows,-1]=-8*r
        k=np.arange(2*n)
        J[m+k,k]=1; J[m+k,-1]=-1
        J[m+2*n+k,k]=-1; J[m+2*n+k,-1]=-1
        return J
    fj=lambda z: np.concatenate([np.zeros(2*n),[-1]])
    res=minimize(f,z0,jac=fj,constraints=[{'type':'ineq','fun':cons,'jac':jac}],method='SLSQP',options={'maxiter':500,'ftol':1e-15})
    X=np.clip(res.x[:-1].reshape(n,2),0,1)
    return X
rng=np.random.default_rng(int(sys.argv[1]))
best=0;bestP=None
import time;t=time.time()
while time.time()-t<150:
    P=rng.random((n,2))*0.8+0.1
    # quick repulsion
    for it in range(200):
        d=P[:,None]-P[None]; D=np.sqrt((d**2).sum(-1))+np.eye(n)
        F=(d/D[...,None]**3*(D<0.3)[...,None]).sum(1)
        P=np.clip(P+0.0005*F/ (np.abs(F).max()+1e-9)*20,0.05,0.95)
    P=polish(P); P=polish(P)
    s=score(P)
    if s>best+1e-12:
        best=s;bestP=P;print(best,flush=True)
np.savetxt(f'/tmp/e1/c86a19ecb/w/best{sys.argv[1]}.txt',bestP,fmt='%.15f')
print('final',best)
