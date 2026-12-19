import os
os.environ['OMP_NUM_THREADS']='1'
import numpy as np, sys, time
N=17
def h(a): return 0.5*(np.abs(np.cos(a))+np.abs(np.sin(a)))
def ovl_one(i,x,y,t,xi,yi,ti):
    # return True if square i (xi,yi,ti) overlaps any other
    m=np.ones(N,bool); m[i]=False
    dx=xi-x[m]; dy=yi-y[m]; tB=t[m]
    d2=dx*dx+dy*dy
    close=d2<2.0
    if not close.any(): return False
    dx=dx[close]; dy=dy[close]; tB=tB[close]
    tA=np.full_like(tB,ti)
    best=np.full(len(tB),np.inf)
    for ph,oth in ((tA,tB),(tA+np.pi/2,tB),(tB,tA),(tB+np.pi/2,tA)):
        o=0.5+h(oth-ph)-np.abs(dx*np.cos(ph)+dy*np.sin(ph))
        best=np.minimum(best,o)
    return (best>0).any()
I,J=np.triu_indices(N,1)
def ovl_all(x,y,t):
    dx=x[I]-x[J]; dy=y[I]-y[J]; tA=t[I]; tB=t[J]
    best=np.full(len(I),np.inf)
    for ph,oth in ((tA,tB),(tA+np.pi/2,tB),(tB,tA),(tB+np.pi/2,tA)):
        o=0.5+h(oth-ph)-np.abs(dx*np.cos(ph)+dy*np.sin(ph))
        best=np.minimum(best,o)
    return best.max()>0
def mc(x,y,t,s,steps,rng,dl=0.05,da=0.05,shrink_every=200):
    acc=0; tried=0
    for st in range(steps):
        i=rng.integers(N)
        xi=x[i]+rng.normal(0,dl); yi=y[i]+rng.normal(0,dl); ti=t[i]+rng.normal(0,da)
        hi=h(ti)
        tried+=1
        if xi-hi<0 or yi-hi<0 or xi+hi>s or yi+hi>s: continue
        if ovl_one(i,x,y,t,xi,yi,ti): continue
        x[i]=xi;y[i]=yi;t[i]=ti; acc+=1
        if st%shrink_every==0:
            # tight box: shift to origin, compute s
            hh=h(t)
            x-= (x-hh).min(); y-=(y-hh).min()
            s=max((x+hh).max(),(y+hh).max())
            for f in (1e-2,3e-3,1e-3,3e-4,1e-4,3e-5):
                x2=x*(1-f)+hh*f; y2=y*(1-f)+hh*f  # keep near walls
                x2=x*(1-f); y2=y*(1-f)
                x2-= (x2-hh).min(); y2-=(y2-hh).min()
                s2=max((x2+hh).max(),(y2+hh).max())
                if s2<s and not ovl_all(x2,y2,t):
                    x[:]=x2;y[:]=y2;s=s2;break
        if st%2000==0 and st>0:
            r=acc/tried; acc=0;tried=0
            if r<0.2: dl*=0.8;da*=0.8
            elif r>0.4: dl*=1.2;da*=1.2
            dl=min(dl,0.3); da=min(da,0.5)
    return x,y,t,s,dl,da
if __name__=='__main__':
    seed=int(sys.argv[1]); T=float(sys.argv[2])
    rng=np.random.default_rng(seed)
    # start: sparse grid in 7x7 box
    s=7.0
    pos=rng.permutation(36)[:N]
    x=(pos%6)*1.15+0.6; y=(pos//6)*1.15+0.6; t=np.zeros(N)
    x=x.astype(float); y=y.astype(float)
    t0=time.time(); dl,da=0.05,0.05; it=0
    while time.time()-t0<T:
        x,y,t,s,dl,da=mc(x,y,t,s,20000,rng,dl,da)
        it+=1
        print(round(time.time()-t0),round(s,5),round(dl,5),flush=True)
    np.save(f'mc_{seed}.npy',np.concatenate([x,y,t,[s]]))
