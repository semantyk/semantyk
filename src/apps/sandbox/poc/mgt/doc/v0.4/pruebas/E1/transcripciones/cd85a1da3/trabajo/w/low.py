import numpy as np, scipy.stats as st
from scipy import integrate
p=0.21
Vc=[(1-p,0.7642,0.0454),(p,2.0739,0.127)]
def Ucands():
    m,s=1.0,0.21
    k=(m/s)**2
    yield 'normal',st.norm(m,s)
    yield 'gamma',st.gamma(k,scale=m/k)
    sl=np.sqrt(np.log(1+s*s)); yield 'lognorm',st.lognorm(sl,scale=np.exp(-sl*sl/2))
    # weibull with cv .21
    yield 'weibull',st.weibull_min(5.8,scale=1/ st.weibull_min(5.8).mean())
for name,U in Ucands():
  out=[]
  for rho in [0.11,0.15,0.3,0.5]:
    tot=0
    for w,mu,sd in Vc:
      for Vd in [st.norm(mu,sd), st.lognorm(np.sqrt(np.log(1+(sd/mu)**2)),scale=mu)]:
        f=lambda x: U.pdf(x)*Vd.expect(lambda v: np.maximum(v-x/rho,0),lb=x/rho, ub=mu+12*sd)
        val,_=integrate.quad(f,0,rho*(mu+12*sd),limit=200)
        out.append((rho,Vd.dist.name,w*val))
  print(name,[ (r,d[:4],f'{x:.2e}') for r,d,x in out])
