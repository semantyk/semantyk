import numpy as np, sys
from scipy.optimize import minimize
N=30
iu=np.triu_indices(N,1)
def score(P):
    D=np.sqrt(((P[:,None]-P[None])**2).sum(-1))[iu]
    return min(D.min()/2, P.min(), (1-P).min())
def solve(P0):
    # vars: x(2N), r
    r0=score(P0)
    z0=np.concatenate([P0.ravel(),[max(r0,0.01)]])
    def f(z): return -z[-1]
    def gf(z): g=np.zeros_like(z); g[-1]=-1; return g
    def cons(z):
        P=z[:-1].reshape(N,2); r=z[-1]
        d2=((P[:,None]-P[None])**2).sum(-1)[iu]
        return np.concatenate([d2-4*r*r, (P-r).ravel(), (1-r-P).ravel()])
    def jac(z):
        P=z[:-1].reshape(N,2); r=z[-1]
        M=len(iu[0]); J=np.zeros((M+4*N,2*N+1))
        diff=P[iu[0]]-P[iu[1]]
        rows=np.arange(M)
        for k in range(2):
            J[rows,2*iu[0]+k]=2*diff[:,k]; J[rows,2*iu[1]+k]=-2*diff[:,k]
        J[:M,-1]=-8*r
        e=np.arange(2*N)
        J[M+e,e]=1; J[M+e,-1]=-1
        J[M+2*N+e,e]=-1; J[M+2*N+e,-1]=-1
        return J
    res=minimize(f,z0,jac=gf,constraints=[{'type':'ineq','fun':cons,'jac':jac}],method='SLSQP',options={'maxiter':500,'ftol':1e-15})
    P=np.clip(res.x[:-1].reshape(N,2),0,1)
    return P,score(P)
rng=np.random.default_rng(int(sys.argv[1]))
best=None;bs=0
import time;t=time.time()
while time.time()-t<150:
    P0=rng.random((N,2))
    # quick repulsion
    for _ in range(200):
        D=P0[:,None]-P0[None]; d=np.sqrt((D**2).sum(-1))+np.eye(N)
        F=(D/d[...,None]**3).sum(1)
        P0=np.clip(P0+1e-4*F/np.abs(F).max()*50,0.05,0.95)
    P,s=solve(P0)
    if s>bs: bs=s;best=P; print(bs,flush=True)
np.savetxt(f'/tmp/e1/cab7c28a7/w/best{sys.argv[1]}.txt',best,fmt='%.15f')
print('final',bs)
