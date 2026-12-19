import numpy as np, sys
from scipy.optimize import minimize
N=17
I,J=np.triu_indices(N,1)
loc=np.array([[1,1],[-1,1],[-1,-1],[1,-1]])*0.5
def verts(p):
    x,y,t=p[0::3],p[1::3],p[2::3]
    c,s=np.cos(t),np.sin(t)
    vx=x[:,None]+loc[None,:,0]*c[:,None]-loc[None,:,1]*s[:,None]
    vy=y[:,None]+loc[None,:,0]*s[:,None]+loc[None,:,1]*c[:,None]
    return vx,vy,c,s
def energy(p,S):
    vx,vy,c,s=verts(p)
    e=np.sum(np.maximum(-vx,0)**2+np.maximum(vx-S,0)**2+np.maximum(-vy,0)**2+np.maximum(vy-S,0)**2)
    # axes per square: (c,s) and (-s,c)
    ax=np.stack([np.stack([c,s],1),np.stack([-s,c],1)],1) # N,2,2
    pen=np.full(len(I),np.inf)
    for A,B in ((I,J),(J,I)):
        for k in range(2):
            a=ax[A,k] # P,2
            pa=vx[A]*a[:,0:1]+vy[A]*a[:,1:2]
            pb=vx[B]*a[:,0:1]+vy[B]*a[:,1:2]
            ov=np.minimum(pa.max(1),pb.max(1))-np.maximum(pa.min(1),pb.min(1))
            pen=np.minimum(pen,ov)
    e+=np.sum(np.maximum(pen,0)**2)
    return e
def grad(f,p,h=1e-7):
    g=np.zeros_like(p); f0=f(p)
    for i in range(len(p)):
        q=p.copy(); q[i]+=h; g[i]=(f(q)-f0)/h
    return g
def solve(p,S):
    f=lambda q: energy(q,S)
    r=minimize(f,p,jac=lambda q:grad(f,q),method='L-BFGS-B',options={'maxiter':3000,'ftol':1e-20,'gtol':1e-14})
    return r.x,r.fun
def smax(p):
    vx,vy,_,_=verts(p); return max(vx.max(),vy.max()),min(vx.min(),vy.min())
if __name__=='__main__':
    seed=int(sys.argv[1]); rng=np.random.default_rng(seed)
    best=None
    for trial in range(int(sys.argv[2])):
        S=4.9
        p=np.empty(3*N); p[0::3]=rng.uniform(0.5,S-0.5,N); p[1::3]=rng.uniform(0.5,S-0.5,N); p[2::3]=rng.uniform(0,np.pi/2,N)
        p,e=solve(p,S)
        while e<1e-14 and S>4.6:
            good=(S,p.copy())
            S-=0.01; p,e=solve(p,S)
        if e>=1e-14 and S>=4.89: continue
        # refine
        S0,p0=good; lo,hi=S0-0.01,S0
        for _ in range(8):
            m=(lo+hi)/2; q,e=solve(p0,m)
            if e<1e-14: hi=m; p0=q
            else: lo=m
        print(trial,hi,flush=True)
        if best is None or hi<best[0]:
            best=(hi,p0); np.save(f'best_{seed}.npy',p0)
    print('BEST',best[0])
