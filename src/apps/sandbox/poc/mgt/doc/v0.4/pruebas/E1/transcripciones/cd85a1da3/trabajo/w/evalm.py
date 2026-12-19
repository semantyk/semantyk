import sys, json; sys.path.insert(0,'/tmp/e1/cd85a1da3/w')
import numpy as np, scipy.stats as st
from lind import mean_wait
def gam(m,s): k=(m/s)**2; return st.gamma(k,scale=m/k)
Z=[0.3,0.35,0.4,0.45,0.5,0.55,0.6,0.65,0.7,0.75,0.8]
H=[0.9,0.92,0.94,0.95]
def ev(th, h=0.005):
  k,p,m1,s1,s2=th
  U=st.gamma(k,scale=1/k); m2=(1-(1-p)*m1)/p
  V=[(1-p,gam(m1,s1)),(p,gam(m2,s2))]
  return [mean_wait(r,U,V,h=h,tol=1e-12)[0] for r in Z+H]
if __name__=='__main__':
  th=json.loads(sys.argv[1]); h=float(sys.argv[2]) if len(sys.argv)>2 else 0.005
  print(json.dumps({'th':th,'y':ev(th,h)}))
