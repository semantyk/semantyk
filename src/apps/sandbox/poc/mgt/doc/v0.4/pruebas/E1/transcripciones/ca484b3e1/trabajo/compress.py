import numpy as np, sys, time, pickle, glob
from scipy.optimize import minimize
sys.path.insert(0,'/tmp/e1/ca484b3e1')
from sq import *
src=sys.argv[1]; seed=int(sys.argv[2]); T=float(sys.argv[3])
rng=np.random.default_rng(seed)
z=pickle.load(open(src,'rb'))
s,_,mn=check(z); z[:N]-=mn[0]; z[N:2*N]-=mn[1]
def opt(z,s):
    for m in (0.02,0.0):
        z=minimize(eg,z,args=(s,m),jac=True,method='L-BFGS-B',options={'maxiter':5000,'ftol':1e-16,'gtol':1e-13}).x
    return z
t0=time.time(); step=float(sys.argv[4]) if len(sys.argv)>4 else 0.01; best=s; bz=z.copy()
while time.time()-t0<T and step>1e-5:
    st=best-step
    ok=False
    for att in range(12):
        z2=bz.copy()*(st/best) if att==0 else bz.copy()*(st/best)
        if att>0:
            k=rng.choice(N,size=rng.integers(1,5),replace=False)
            z2[k]+=rng.normal(0,0.3,len(k)); z2[N+k]+=rng.normal(0,0.3,len(k)); z2[2*N+k]+=rng.normal(0,0.3,len(k))
            z2+=rng.normal(0,0.01,3*N)
        z2=opt(z2,st)
        if energy(z2,st,0)<1e-20:
            ok=True;break
    if ok:
        bz=z2; best=st; step*=1.3
        ss,w,_=check(bz)
        print("s",st,"check",ss,w,flush=True)
        pickle.dump(bz,open(src.replace('.pkl','')+'_c%d.pkl'%seed,'wb'))
    else:
        step/=2
print("final",best)
