import os
os.environ['OMP_NUM_THREADS']='1'
import numpy as np, sys, time
from mc import h, ovl_one, ovl_all, N
def walls_ok(x,y,t,s):
    hh=h(t); return (x-hh).min()>=0 and (y-hh).min()>=0 and (x+hh).max()<=s and (y+hh).max()<=s
def run(x,y,t,s,P,steps,rng,dl,da,dv):
    acc=0;tr=0;va=0;vt=0
    bs=9;bst=None
    for st in range(steps):
        if rng.random()<1/(N+1):
            vt+=1
            s2=s*np.exp(rng.normal(0,dv)); f=s2/s
            x2=x*f;y2=y*f
            if not walls_ok(x2,y2,t,s2): continue
            dA=s2*s2-s*s
            if rng.random()>=np.exp(-P*dA+N*2*np.log(f)): continue
            if f<1 and ovl_all(x2,y2,t): continue
            x[:]=x2;y[:]=y2;s=s2;va+=1
        else:
            i=rng.integers(N); tr+=1
            xi=x[i]+rng.normal(0,dl); yi=y[i]+rng.normal(0,dl); ti=t[i]+rng.normal(0,da)
            hi=h(ti)
            if xi-hi<0 or yi-hi<0 or xi+hi>s or yi+hi>s: continue
            if ovl_one(i,x,y,t,xi,yi,ti): continue
            x[i]=xi;y[i]=yi;t[i]=ti;acc+=1
        # tight box
        if st%500==0:
            hh=h(t); stt=max((x+hh).max()-(x-hh).min(),(y+hh).max()-(y-hh).min())
            if stt<bs: bs=stt; bst=(x.copy(),y.copy(),t.copy())
    r=acc/max(tr,1); rv=va/max(vt,1)
    dl*= 1.2 if r>0.4 else (0.8 if r<0.2 else 1); da=dl
    dv*= 1.2 if rv>0.4 else (0.8 if rv<0.2 else 1)
    return x,y,t,s,dl,da,dv,bs,bst
if __name__=='__main__':
    seed=int(sys.argv[1]); T=float(sys.argv[2]); P0=float(sys.argv[3]); P1=float(sys.argv[4])
    rng=np.random.default_rng(seed)
    s=7.0; pos=rng.permutation(36)[:N]
    x=(pos%6)*1.15+0.6; y=(pos//6)*1.15+0.6; t=rng.uniform(0,np.pi/2,N)*(seed%2)
    x=x.astype(float); y=y.astype(float)
    t0=time.time(); dl=da=0.05; dv=0.01; best=9
    while time.time()-t0<T:
        fr=(time.time()-t0)/T; P=P0*(P1/P0)**fr
        x,y,t,s,dl,da,dv,bs,bst=run(x,y,t,s,P,10000,rng,dl,da,dv)
        if bs<best: best=bs; B=bst
    print(seed,'best',best,'final s',s,flush=True)
    xb,yb,tb=B; hh=h(tb); xb=xb-(xb-hh).min(); yb=yb-(yb-hh).min()
    np.save(f'npt_{seed}.npy',np.concatenate([xb,yb,tb,[best]]))
