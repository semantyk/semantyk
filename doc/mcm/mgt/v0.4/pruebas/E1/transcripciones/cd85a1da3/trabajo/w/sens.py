import sys; sys.path.insert(0,'/tmp/e1/cd85a1da3/w')
import numpy as np, scipy.stats as st
from lind import mean_wait
def gam(m,s): k=(m/s)**2; return st.gamma(k,scale=m/k)
Z=[0.3,0.35,0.4,0.45,0.5,0.55,0.6,0.65,0.7,0.75,0.8]
H=[0.9,0.92,0.94,0.95]
def model(k,p,m1=0.7639,s1=0.045,s2=0.1252):
  U=st.gamma(k,scale=1/k); m2=(1-(1-p)*m1)/p
  return U,[(1-p,gam(m1,s1)),(p,gam(m2,s2))]
for k,p in [(21.18,0.1805),(21.18,0.19),(18,0.1805),(25,0.1805)]:
  U,V=model(k,p)
  print(k,p,' '.join(f'{mean_wait(r,U,V,h=0.005,tol=1e-12)[0]:.5g}' for r in Z+H))
