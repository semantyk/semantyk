import sys; sys.path.insert(0,'/tmp/e1/cd85a1da3/w')
import numpy as np, scipy.stats as st, time
from lind import mean_wait
def gam(m,s): k=(m/s)**2; return st.gamma(k,scale=m/k)
k=21.18; U=st.gamma(k,scale=1/k)
p=0.1805; m1=0.7639; s1=0.0450; m2=(1-(1-p)*m1)/p; s2=0.1252
V=[(1-p,gam(m1,s1)),(p,gam(m2,s2))]
obs={0.9:1.2484,0.92:1.616,0.94:2.2719,0.95:2.7695}
for h in [0.01,0.005]:
  for rho in [0.9,0.95,0.5]:
    t=time.time(); m,it,EX,VX=mean_wait(rho,U,V,h=h,tol=1e-12); print(h,rho,m,obs.get(rho),it,round(time.time()-t,1))
