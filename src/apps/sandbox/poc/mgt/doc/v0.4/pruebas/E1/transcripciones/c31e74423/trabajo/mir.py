import os
os.environ['OMP_NUM_THREADS']='1'
import numpy as np, sys, time
from opt2 import energy, N
from scipy.optimize import minimize
# mirror about y=x. m pairs, d=N-2m diagonal squares with fixed angles A (0 or pi/4)
def mk(d):
    m=(N-d)//2
    def expand(p,s,A):
        x=p[:m]; y=p[m:2*m]; t=p[2*m:3*m]; u=p[3*m:3*m+d]
        X=np.concatenate([x,y,u]); Y=np.concatenate([y,x,u]); T=np.concatenate([t,-t,A])
        return np.concatenate([X,Y,T])
    def fg(q,mu,A):
        p=q[:-1]; s=q[-1]; z=expand(p,s,A); E,g,gs=energy(z,s)
        gx=g[:N];gy=g[N:2*N];gt=g[2*N:]
        gp=np.concatenate([gx[:m]+gy[m:2*m], gy[:m]+gx[m:2*m], gt[:m]-gt[m:2*m], gx[2*m:]+gy[2*m:]])
        return s+mu*E, np.concatenate([mu*gp,[1+mu*gs]])
    return m,expand,fg
if __name__=='__main__':
    seed=int(sys.argv[1]); T=float(sys.argv[2])
    rng=np.random.default_rng(seed); t0=time.time(); res=[]; best=9
    while time.time()-t0<T:
        d=rng.choice([1,3,5]); m,expand,fg=mk(d)
        A=rng.choice([0,np.pi/4],d)
        s=rng.uniform(5,6.5)
        p=np.concatenate([rng.uniform(0.5,s-0.5,m), rng.uniform(0.5,s-0.5,m), rng.uniform(0,np.pi/2,m), rng.uniform(0.5,s-0.5,d)])
        mm=rng.random(m)<rng.random(); p[2*m:3*m][mm]=0
        for mu in (3,10,30,100,300,1e3,3e3,1e4,1e5,1e6,1e7,1e8):
            r=minimize(fg,np.concatenate([p,[s]]),args=(mu,A),jac=True,method='L-BFGS-B',options={'maxiter':3000,'ftol':1e-18,'gtol':1e-12})
            p,s=r.x[:-1],r.x[-1]
        z=expand(p,s,A); e=energy(z,s)[0]
        if e>1e-12: continue
        res.append((s,d))
        if s<best: best=s; np.save(f'mir_{seed}.npy',np.concatenate([z,[s]]))
    r=sorted(res); print(seed,len(r),best,[(round(a,4),b) for a,b in r[:10]],flush=True)
