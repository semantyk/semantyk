import os
os.environ['OMP_NUM_THREADS']='1'
import numpy as np, sys, time
from opt2 import energy, N
from scipy.optimize import minimize
M=8
def expand(p,s):
    x=p[:M]; y=p[M:2*M]; t=p[2*M:3*M]; t0=p[3*M]
    X=np.concatenate([x,s-x,[s/2]]); Y=np.concatenate([y,s-y,[s/2]]); T=np.concatenate([t,t,[t0]])
    return np.concatenate([X,Y,T])
def fg(q,mu):
    p=q[:-1]; s=q[-1]
    z=expand(p,s); E,g,gs=energy(z,s)
    gx=g[:N];gy=g[N:2*N];gt=g[2*N:]
    gp=np.concatenate([gx[:M]-gx[M:2*M], gy[:M]-gy[M:2*M], gt[:M]+gt[M:2*M], [gt[2*M]]])
    gss=gs+gx[M:2*M].sum()+gy[M:2*M].sum()+0.5*(gx[2*M]+gy[2*M])
    return s+mu*E, np.concatenate([mu*gp,[1+mu*gss]])
def soft(p,s,mu,it=3000):
    r=minimize(fg,np.concatenate([p,[s]]),args=(mu,),jac=True,method='L-BFGS-B',options={'maxiter':it,'ftol':1e-18,'gtol':1e-12})
    return r.x[:-1],r.x[-1]
def run(p,s,mus=(3,10,30,100,300,1e3,3e3,1e4,1e5,1e6,1e7,1e8)):
    for mu in mus: p,s=soft(p,s,mu)
    return p,s
if __name__=='__main__':
    seed=int(sys.argv[1]); T=float(sys.argv[2])
    rng=np.random.default_rng(seed); t0=time.time(); res=[]; best=9
    while time.time()-t0<T:
        s0=rng.uniform(5,6.5)
        p=np.concatenate([rng.uniform(0.5,s0-0.5,M), rng.uniform(0.5,s0/2,M), rng.uniform(0,np.pi/2,M), [rng.uniform(0,np.pi/2)]])
        m=rng.random(M)<rng.random(); p[2*M:3*M][m]=0
        if rng.random()<0.5: p[3*M]=rng.choice([0,np.pi/4])
        p,s=run(p,s0)
        z=expand(p,s); e=energy(z,s)[0]
        if e>1e-12: continue
        res.append(s)
        if s<best: best=s; np.save(f'sym_{seed}.npy',np.concatenate([z,[s]]))
    r=np.sort(res); print(seed,len(r),best,np.round(r[:10],4),flush=True)
