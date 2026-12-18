import numpy as np, json, sys
from scipy.optimize import minimize
P=np.loadtxt('/tmp/e2/r93096a37/poligono.csv',delimiter=',',skiprows=1)
N=30; A=P; B=np.roll(P,-1,axis=0)
def inside(X):
    x=X[:,0][:,None]; y=X[:,1][:,None]
    ax,ay,bx,by=A[:,0],A[:,1],B[:,0],B[:,1]
    c=((ay>y)!=(by>y)) & (x < (bx-ax)*(y-ay)/(by-ay+1e-300)+ax)
    return c.sum(1)%2==1
def segproj(X):
    d=B-A; L=(d**2).sum(1)
    t=np.clip(((X[:,None,:]-A[None])*d[None]).sum(2)/L,0,1)
    Q=A[None]+t[...,None]*d[None]
    D=np.linalg.norm(X[:,None,:]-Q,axis=2)
    k=D.argmin(1)
    return Q[np.arange(len(X)),k], D[np.arange(len(X)),k]
def sdist(X):
    Q,D=segproj(X); return np.where(inside(X),D,-D)
def project(X):
    ins=inside(X)
    if ins.all(): return X
    Q,_=segproj(X); X=X.copy(); X[~ins]=Q[~ins]; return X
def mind(X):
    D=np.linalg.norm(X[:,None]-X[None],axis=2); D[np.diag_indices(len(X))]=np.inf; return D.min()
lo=P.min(0); hi=P.max(0)
def randin(n,rng):
    out=[]
    while len(out)<n:
        Z=rng.uniform(lo,hi,(200,2)); Z=Z[inside(Z)]; out.extend(Z.tolist())
    return np.array(out[:n])
def relax(X,rng,iters=600):
    for it in range(iters):
        dm=mind(X)
        Dv=X[:,None]-X[None]; D=np.linalg.norm(Dv,axis=2)+np.eye(N)
        p=8+40*it/iters
        w=(dm/D)**(p+2); w[np.diag_indices(N)]=0
        F=(w[...,None]*Dv).sum(1)
        step=0.02*dm*(1-it/iters)+0.001*dm
        nF=np.linalg.norm(F,axis=1,keepdims=True)+1e-12
        X=project(X+step*F/np.maximum(nF,np.max(nF)*0.0+1e-12)*np.minimum(1,nF/ (nF.max())) )
    return X
def polish(X):
    t0=mind(X)
    D=np.linalg.norm(X[:,None]-X[None],axis=2)
    iu=np.triu_indices(N,1); m=D[iu]<1.6*t0; I=iu[0][m]; J=iu[1][m]
    def cons(z):
        Y=z[:-1].reshape(N,2); t=z[-1]
        Dd=np.linalg.norm(Y[I]-Y[J],axis=1)
        return np.concatenate([Dd-t, sdist(Y)])
    def jac(z):
        Y=z[:-1].reshape(N,2)
        M=np.zeros((len(I)+N,2*N+1))
        V=Y[I]-Y[J]; Dd=np.linalg.norm(V,axis=1)[:,None]; U=V/Dd
        r=np.arange(len(I))
        M[r,2*I]=U[:,0];M[r,2*I+1]=U[:,1];M[r,2*J]=-U[:,0];M[r,2*J+1]=-U[:,1];M[r,-1]=-1
        Q,Dq=segproj(Y); ins=inside(Y)
        G=(Y-Q)/np.maximum(Dq,1e-12)[:,None]; G[~ins]*=-1
        G[~ins]=-(Y-Q)[~ins]/np.maximum(Dq,1e-12)[~ins,None]
        G[ins]=(Y-Q)[ins]/np.maximum(Dq,1e-12)[ins,None]
        k=np.arange(N); M[len(I)+k,2*k]=G[:,0]; M[len(I)+k,2*k+1]=G[:,1]
        return M
    z0=np.concatenate([X.ravel(),[t0]])
    r=minimize(lambda z:-z[-1],z0,jac=lambda z:np.r_[np.zeros(2*N),-1.0],constraints=[{'type':'ineq','fun':cons,'jac':jac}],method='SLSQP',options={'maxiter':300,'ftol':1e-12})
    Y=r.x[:-1].reshape(N,2)
    Y=project(Y)
    # shrink into interior safety
    return Y
if __name__=='__main__':
    seed=int(sys.argv[1]); R=int(sys.argv[2])
    rng=np.random.default_rng(seed); best=None;bv=0
    for r in range(R):
        X=relax(randin(N,rng),rng)
        v0=mind(X)
        Y=polish(X)
        ok=(sdist(Y)>=-1e-10).all()
        v=mind(Y) if ok else 0
        if v<v0: Y,v=X,v0
        if v>bv:
            bv=v;best=Y; json.dump({'puntos':best.tolist(),'v':bv},open(f'/tmp/e2/r93096a37/s/best_{seed}.json','w'))
        print(r,round(v0,5),round(v,6),flush=True)
    json.dump({'puntos':best.tolist(),'v':bv},open(f'/tmp/e2/r93096a37/s/best_{seed}.json','w'))
    print('BEST',bv)
