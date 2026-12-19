import sys,time,os;sys.path.insert(0,'/tmp/e1/c45c8f7db/work');import model2 as M,numpy as np
from scipy.optimize import minimize
tag=sys.argv[1]; NZ=int(sys.argv[2]); sa=float(sys.argv[3])
M.NZ=NZ; M.Z=np.linspace(-3,3,NZ)
f='/tmp/e1/c45c8f7db/work/p_%s.npy'%tag
p0=np.load(f) if os.path.exists(f) else np.load('/tmp/e1/c45c8f7db/work/p_base.npy')
p0=p0.copy()
if sa>0: p0[2]=np.log(sa)
idx=[i for i in range(len(p0)) if not (sa>0 and i==2)]
def fn(q):
    p=p0.copy(); p[idx]=q; return M.negll(p)
t0=time.time()
class Stop(Exception): pass
def cb(q):
    p=p0.copy(); p[idx]=q; np.save(f,p)
    if time.time()-t0>145: raise Stop
try:
    r=minimize(fn,p0[idx],method='L-BFGS-B',callback=cb,options={'maxiter':1000}); p=p0.copy(); p[idx]=r.x; np.save(f,p); print('done',r.fun,r.message)
except Stop: print('partial')
p=np.load(f); print('ll',-M.negll(p))
phi,se,sa,sb,lk,ca,cb_,mu=M.unpack(p)
print('phi',phi,'se',se,'sa',sa,'sb',sb,'k',np.exp(lk),'season',ca,cb_)
