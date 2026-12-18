import sys; sys.path.insert(0,'s')
from solver import *
import time
Ud=stats.gamma(21.2,scale=1/21.2)
comps=make_V(0.82,0.764,2.074,0.06)
for rho in [0.5,0.8,0.9]:
  for h in [0.01,0.005,0.0025]:
    L=int((6+12/(1-rho))/h)
    t=time.time(); m,_=mean_wait(Ud,comps,rho,h,L=L,tol=1e-11); print(rho,h,m,time.time()-t,flush=True)
