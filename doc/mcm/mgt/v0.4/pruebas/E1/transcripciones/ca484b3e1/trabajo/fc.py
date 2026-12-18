import numpy as np, sys, time, pickle
from scipy.optimize import minimize
sys.path.insert(0,'/tmp/e1/ca484b3e1')
from sq import *
seed=int(sys.argv[1]); T=float(sys.argv[2]); target=float(sys.argv[3])
rng=np.random.default_rng(seed)
def opt(z,s,it=2000):
    return minimize(eg,z,args=(s,0.0),jac=True,method='L-BFGS-B',options={'maxiter':it,'ftol':1e-16,'gtol':1e-13}).x
t0=time.time(); res=[]
while time.time()-t0<T:
    s=5.6
    z=np.concatenate([rng.uniform(0.5,s-0.5,N),rng.uniform(0.5,s-0.5,N),rng.uniform(0,np.pi/2,N)])
    z=opt(z,s)
    sch=np.linspace(5.6,target,40)
    for s in sch[1:]:
        z[:2*N]*=s/(s+ (sch[0]-sch[1]))
        z+=rng.normal(0,0.003,3*N)
        z=opt(z,s,500)
    z=opt(z,target,5000)
    E=energy(z,target)
    # find feasible s
    lo=target; zz=z
    for s2 in np.arange(target,4.75,0.002):
        z2=opt(z,s2,5000)
        if energy(z2,s2)<1e-20: lo=s2; zz=z2; break
    res.append((lo,E))
    print("%.4f %.3e"%(lo,E),flush=True)
    pickle.dump(zz,open('/tmp/e1/ca484b3e1/fc_%d_%d.pkl'%(seed,len(res)),'wb'))
