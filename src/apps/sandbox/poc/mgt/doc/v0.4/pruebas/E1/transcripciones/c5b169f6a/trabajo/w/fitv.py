import sys,os; V=sys.argv[1]; sys.argv=['x',V]
exec(open('w/hmm.py').read())
f=f'w/th_{V}.npy'
if os.path.exists(f): th0=np.load(f)
else: t=np.load('w/th_sin.npy'); th0=np.r_[t,np.zeros(S)]
print(V,'start',nll(th0))
import time; T0=time.time()
class Stop(Exception): pass
best=[th0]
def cb(x):
    best[0]=x.copy(); np.save(f,x)
    if time.time()-T0>150: raise Stop
try:
    r=minimize(nll,th0,method='L-BFGS-B',callback=cb,options={'maxiter':800}); print(V,'DONE',r.fun,r.message); np.save(f,r.x); x=r.x
except Stop: x=best[0]; print(V,'partial',nll(x))
d=unpack(x); print(V,d['sA'],d['sB'],d['sB2'],d['phi'],d['sig'],d['lk'],np.round(x[-S:],2))
