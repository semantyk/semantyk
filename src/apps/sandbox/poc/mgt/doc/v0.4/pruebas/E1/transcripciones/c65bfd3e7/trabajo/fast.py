import numpy as np, sys, time
from opt3 import *
from check import polys, sep
def repair(p):
    A=p.reshape(-1,3).copy()
    P=polys(A); worst=0
    for i in range(N):
        for j in range(i+1,N):
            worst=min(worst,sep(P[i],P[j]))
    d=2*(-worst)+1e-12
    A[:,:2]*=(1+d)
    P=polys(A); V=np.vstack(P)
    A[:,0]-=V[:,0].min()-1e-12; A[:,1]-=V[:,1].min()-1e-12
    P=polys(A); V=np.vstack(P)
    return V.max(),A
if __name__=='__main__':
    seed=int(sys.argv[1]); T=float(sys.argv[2]); mode=sys.argv[3]; rng=np.random.default_rng(seed)
    A0=np.loadtxt('base.txt'); p0=A0.reshape(-1)
    t0=time.time(); best=9
    while time.time()-t0<T:
        if mode=='g':
            sig=rng.choice([0.1,0.2,0.3,0.4]); S=4.707+0.3
            p=p0.copy(); p[0::3]*=S/4.707; p[1::3]*=S/4.707; p+=rng.normal(0,sig,3*N)
        else:
            sig=0; S=5.4
            p=np.empty(3*N); p[0::3]=rng.uniform(0.5,S-0.5,N); p[1::3]=rng.uniform(0.5,S-0.5,N); p[2::3]=rng.uniform(0,np.pi/2,N)
        p,_=solve(p,S,it=1000)
        p,S=compress(p,S,mus=(1e2,1e4,1e6,1e8),it=1500)
        s,A=repair(p)
        print(seed,sig,round(S,5),round(s,5),round(time.time()-t0),flush=True)
        if s<best: best=s; np.savetxt(f'f_{seed}.txt',A,fmt='%.16f')
