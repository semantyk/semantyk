import numpy as np, sys, pickle, time
sys.path.insert(0,'/tmp/e1/ca484b3e1')
from sq import *
from pmin import run
src=sys.argv[1]; seed=int(sys.argv[2]); T=float(sys.argv[3]); outf=sys.argv[4]
rng=np.random.default_rng(seed)
if src=='rand':
    z=np.concatenate([rng.uniform(0.5,5,N),rng.uniform(0.5,5,N),rng.uniform(0,np.pi/2,N)])
    z,(s,_,_)=run(z,5.5,mus=(1e1,1e2,1e3,1e4,1e5,1e6))
    print('start',s,flush=True)
else:
    z=pickle.load(open(src,'rb')); s=check(z)[0]
best=s; bz=z.copy(); t0=time.time()
cur=z.copy(); curs=s
it=0
while time.time()-t0<T:
    it+=1
    z2=cur.copy()
    r=rng.random()
    if r<0.35:
        k=rng.choice(N,size=rng.integers(1,3),replace=False)
        z2[k]=rng.uniform(0.5,curs-0.5,len(k)); z2[N+k]=rng.uniform(0.5,curs-0.5,len(k)); z2[2*N+k]=rng.uniform(0,np.pi/2,len(k))
    elif r<0.6:
        a,b=rng.choice(N,2,replace=False)
        z2[[a,b]]=z2[[b,a]]; z2[[N+a,N+b]]=z2[[N+b,N+a]]; z2[[2*N+a,2*N+b]]=z2[[2*N+b,2*N+a]]
        z2[2*N+a]+=rng.normal(0,0.3); z2[2*N+b]+=rng.normal(0,0.3)
    elif r<0.8:
        k=rng.choice(N,size=rng.integers(1,5),replace=False)
        z2[2*N+k]+=rng.normal(0,0.3,len(k))
    else:
        z2+=rng.normal(0,0.05,3*N)
    z2,(s2,w,_)=run(z2,curs,mus=(1e1,1e2,1e3,1e4,1e5,1e6))
    if w>1e-10: continue
    if s2<curs-1e-6 or rng.random()<0.15*np.exp(-(s2-curs)/0.005):
        cur,curs=z2,s2
    if s2<best-1e-6:
        best=s2; bz=z2.copy(); pickle.dump(bz,open(outf,'wb'))
        print("%.1f best %.6f"%(time.time()-t0,best),flush=True)
    if time.time()-t0>0 and rng.random()<0.02: cur,curs=bz.copy(),best
print("final",best,"iters",it)
