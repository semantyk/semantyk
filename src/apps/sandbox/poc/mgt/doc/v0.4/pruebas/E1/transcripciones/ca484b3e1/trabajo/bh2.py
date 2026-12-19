import numpy as np, sys, time, pickle
from scipy.optimize import minimize
sys.path.insert(0,'/tmp/e1/ca484b3e1')
from sq import *
s=float(sys.argv[1]); seed=int(sys.argv[2]); T=float(sys.argv[3]); init=sys.argv[4] if len(sys.argv)>4 else None
rng=np.random.default_rng(seed)
def opt(z):
    for m in (0.05,0.0):
        z=minimize(eg,z,args=(s,m),jac=True,method='L-BFGS-B',options={'maxiter':3000,'ftol':1e-16,'gtol':1e-13}).x
    return z
def rand():
    z=np.concatenate([rng.uniform(1.2,s-1.2,N),rng.uniform(1.2,s-1.2,N),rng.uniform(0,np.pi/2,N)])
    pts=set()
    sides=rng.choice(4,size=rng.integers(1,4),replace=False)
    for sd in sides:
        L=rng.integers(3,5)
        off=rng.uniform(0,s-L) if rng.random()<0.5 else 0
        for q in range(L):
            a=off+0.5+q
            p={0:(a,0.5),1:(0.5,a),2:(a,s-0.5),3:(s-0.5,a)}[sd]
            pts.add((round(p[0],3),round(p[1],3)))
    pts=list(pts)[:N]
    for k,p in enumerate(pts):
        z[k]=p[0];z[N+k]=p[1];z[2*N+k]=0
    return opt(z)
t0=time.time()
if init:
    z=pickle.load(open(init,'rb')); f=check(z)[0]; z[:2*N]*=s/f; z=opt(z)
else:
    z=rand()
E=energy(z,s); bestE=E; temp=1e-4; stall=0
while time.time()-t0<T:
    z2=z.copy()
    r=rng.random()
    if r<0.4:
        k=rng.choice(N,size=rng.integers(1,3),replace=False)
        z2[k]=rng.uniform(0.5,s-0.5,len(k)); z2[N+k]=rng.uniform(0.5,s-0.5,len(k)); z2[2*N+k]=rng.uniform(0,np.pi/2,len(k))
    elif r<0.7:
        k=rng.choice(N,size=rng.integers(1,6),replace=False)
        z2[2*N+k]+=rng.normal(0,0.4,len(k))
        z2[k]+=rng.normal(0,0.2,len(k)); z2[N+k]+=rng.normal(0,0.2,len(k))
    else:
        z2+=rng.normal(0,0.08,3*N)
    z2=opt(z2); E2=energy(z2,s)
    if E2<E or rng.random()<np.exp(-(E2-E)/temp):
        z,E=z2,E2
    if E<bestE-1e-12:
        bestE=E; bz=z.copy(); stall=0
        print(time.time()-t0,"bestE",bestE,flush=True)
        pickle.dump(bz,open('/tmp/e1/ca484b3e1/bh_%s_%d.pkl'%(s,seed),'wb'))
        if bestE<1e-20: print("FEASIBLE");break
    else:
        stall+=1
    if stall>60:
        z=rand(); E=energy(z,s); stall=0; print("restart",flush=True)
