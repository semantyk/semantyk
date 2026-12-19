import sys,time; sys.path.insert(0,'s')
from solver import *
obs_hi=np.array([1.2484,1.616,2.2719,2.7695])
k=21.2; Ud=stats.gamma(k,scale=1/k)
for p,a,b in [(0.82,0.764,2.074),(0.8,0.75,2.0),(0.79,0.764,2.074)]:
    t=time.time()
    comps=make_V(p,a,b,0.06)
    m=sum(w*c.mean() for w,c in comps)
    hi=np.array([W(Ud,comps,r) for r in (0.9,0.92,0.94,0.95)]); lo=[low_y(Ud,comps,r) for r in (0.05,0.08,0.11,0.15)]
    print(p,a,b,'Vm',round(m,4),np.round(hi,4),np.round(hi/obs_hi,4),np.array(lo),time.time()-t,flush=True)
