import numpy as np, sys, time
from opt2 import *
def egS(z,mu):
    p=z[:-1]; S=z[-1]
    e,g=eg(p,S)
    x,y,vx,vy,c,s=verts(p)
    dS=-2*np.sum(np.maximum(vx-S,0))-2*np.sum(np.maximum(vy-S,0))
    return S+mu*e, np.append(mu*g,1+mu*dS)
def compress(p,S,mus=(1e1,1e2,1e3,1e4,1e5,1e6,1e7,1e8),it=3000):
    z=np.append(p,S)
    for mu in mus:
        r=minimize(lambda q:egS(q,mu),z,jac=True,method='L-BFGS-B',options={'maxiter':it,'ftol':1e-16,'gtol':1e-12,'maxcor':30})
        z=r.x
    return z[:-1],z[-1]
def finalize(p,S,TOL=1e-20):
    # find feasible S near
    hi=S+0.02; q,e=solve(p,hi)
    k=0
    while e>TOL and k<5: hi+=0.02; q,e=solve(q,hi); k+=1
    if e>TOL: return None
    lo=S-0.005; pb=q
    for _ in range(14):
        m=(lo+hi)/2; q2,e2=solve(pb,m)
        if e2<TOL: hi=m; pb=q2
        else: lo=m
    return hi,pb
if __name__=='__main__':
    seed=int(sys.argv[1]); T=float(sys.argv[2]); rng=np.random.default_rng(seed)
    t0=time.time(); best=9
    while time.time()-t0<T:
        S=6.5
        p=np.empty(3*N); p[0::3]=rng.uniform(0.5,S-0.5,N); p[1::3]=rng.uniform(0.5,S-0.5,N); p[2::3]=rng.uniform(0,np.pi/2,N)
        p,_=solve(p,S)
        p,S=compress(p,S)
        print(seed,'compressed',round(S,5),round(time.time()-t0),flush=True)
        if S<best+0.01:
            res=finalize(p,S)
            if res:
                print(seed,'final',res[0],flush=True)
                if res[0]<best: best=res[0]; np.save(f'c_{seed}.npy',res[1])
