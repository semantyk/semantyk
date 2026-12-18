import numpy as np, sys, time
from scipy.optimize import minimize
N=30
iu=np.triu_indices(N,1)
def score(P):
    d=np.sqrt(((P[:,None,:]-P[None,:,:])**2).sum(-1))[iu].min()/2
    b=min(P.min(),(1-P).max()*0+ (1-P).min())
    return min(d,b)
def solve(P0):
    r0=max(score(P0),0.01)
    z0=np.concatenate([P0.ravel(),[r0]])
    def f(z): return -z[-1]
    def gf(z):
        g=np.zeros_like(z); g[-1]=-1; return g
    def cons(z):
        P=z[:-1].reshape(N,2); r=z[-1]
        D=P[iu[0]]-P[iu[1]]
        c1=(D**2).sum(1)-4*r*r
        c2=np.concatenate([P.ravel()-r,1-r-P.ravel()])
        return np.concatenate([c1,c2])
    def jac(z):
        P=z[:-1].reshape(N,2); r=z[-1]
        M=len(iu[0]); J=np.zeros((M+4*N,2*N+1))
        D=P[iu[0]]-P[iu[1]]
        rows=np.arange(M)
        J[rows,2*iu[0]]=2*D[:,0]; J[rows,2*iu[0]+1]=2*D[:,1]
        J[rows,2*iu[1]]=-2*D[:,0]; J[rows,2*iu[1]+1]=-2*D[:,1]
        J[:M,-1]=-8*r
        J[M+np.arange(2*N),np.arange(2*N)]=1; J[M:M+2*N,-1]=-1
        J[M+2*N+np.arange(2*N),np.arange(2*N)]=-1; J[M+2*N:,-1]=-1
        return J
    res=minimize(f,z0,jac=gf,method='SLSQP',constraints=[{'type':'ineq','fun':cons,'jac':jac}],
                 bounds=[(0,1)]*(2*N)+[(0,0.5)],options={'maxiter':500,'ftol':1e-15})
    P=res.x[:-1].reshape(N,2)
    return P,score(P)
seed=int(sys.argv[1]); rng=np.random.default_rng(seed)
best=0;bp=None;t=time.time()
while time.time()-t<float(sys.argv[2]):
    P0=rng.random((N,2))
    # quick repulsion
    P,s=solve(P0)
    if s>best+1e-12:
        best=s;bp=P;print(seed,best,flush=True)
        np.savetxt(f'/tmp/e1/ce183ae24/w/best_{seed}.txt',bp,fmt='%.15f')
