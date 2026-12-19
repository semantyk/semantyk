import numpy as np
from scipy import stats, integrate
# V mixture
p=0.2; mlo=0.75; mhi=2.0; cv=0.06
def Vcomp(m): return stats.norm(m, cv*m)
Ufams={'norm':stats.norm(1,0.21),'gamma':stats.gamma(1/0.21**2,scale=0.21**2),
 'lognorm':stats.lognorm(np.sqrt(np.log(1+0.21**2)),scale=1/np.sqrt(1+0.21**2)),
 'weib':None}
from scipy.optimize import brentq
from scipy.special import gamma as G
# weibull with cv .21
k=brentq(lambda k: np.sqrt(G(1+2/k)/G(1+1/k)**2-1)-0.21,2,20); Ufams['weib']=stats.weibull_min(k,scale=1/G(1+1/k))
for name,U in Ufams.items():
  out=[]
  for rho in [0.05,0.08,0.11,0.15,0.2,0.3]:
    # E[(V-A)^+], A=U/rho; integrate over v
    tot=0
    for w,m in ((p,mhi),(1-p,mlo)):
      Vd=Vcomp(m)
      f=lambda v: Vd.pdf(v)*integrate.quad(lambda a: (v-a)*U.pdf(a*rho)*rho,0,v)[0]
      tot+=w*integrate.quad(f,m-8*cv*m,m+8*cv*m,limit=200)[0]
    out.append(tot)
  print(name,['%.3g'%x for x in out])
