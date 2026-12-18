import sys, json; sys.path.insert(0,'/tmp/e1/cd85a1da3/w')
import numpy as np, scipy.stats as st
from lind import mean_wait
Z=[0.3,0.35,0.4,0.45,0.5,0.55,0.6,0.65,0.7,0.75,0.8]; H=[0.9,0.92,0.94,0.95]
fam=sys.argv[2]; th=json.loads(sys.argv[1]); h=float(sys.argv[3])
def comp(m,s):
  if fam=='gamma': k=(m/s)**2; return st.gamma(k,scale=m/k)
  if fam=='norm': return st.norm(m,s)
  sl=np.sqrt(np.log(1+(s/m)**2)); return st.lognorm(sl,scale=m*np.exp(-sl*sl/2))
k,p,m1,s1,s2=th; U=st.gamma(k,scale=1/k); m2=(1-(1-p)*m1)/p
V=[(1-p,comp(m1,s1)),(p,comp(m2,s2))]
print(fam,h,' '.join(f'{mean_wait(r,U,V,h=h,tol=1e-12)[0]:.5g}' for r in Z+H))
