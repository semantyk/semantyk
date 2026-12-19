import sys,time,os;sys.path.insert(0,'/tmp/e1/c45c8f7db/work');import model2 as M,numpy as np
from scipy.optimize import minimize
tag=sys.argv[1]; f='/tmp/e1/c45c8f7db/work/p_%s.npy'%tag
if len(sys.argv)>2: M.OPT['bfloor_cens']=sys.argv[2]=='1'
p0=np.load(f) if os.path.exists(f) else M.init()
t0=time.time(); best=[p0,M.negll(p0)]
class Stop(Exception): pass
def cb(x):
    v=M.negll(x); best[0]=x.copy(); best[1]=v; np.save(f,x)
    if time.time()-t0>150: raise Stop
try:
    r=minimize(M.negll,p0,method='L-BFGS-B',callback=cb,options={'maxiter':1000}); np.save(f,r.x); print('done',r.fun,r.message)
except Stop: print('partial',best[1])
phi,se,sa,sb,lk,ca,cb_,mu=M.unpack(np.load(f))
print('phi',phi,'se',se,'sa',sa,'sb',sb,'k',np.exp(lk),'season',ca,cb_)
