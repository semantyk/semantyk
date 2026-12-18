import numpy as np, scipy.stats as st
from scipy import integrate
def gam(m,s): kk=(m/s)**2; return st.gamma(kk,scale=m/kk)
p=0.1805; m1=0.7639; m2=(1-(1-p)*m1)/p
Vc=[(1-p,gam(m1,0.045)),(p,gam(m2,0.1252))]
for k in [16,18,19,20,21,22,24]:
  U=st.gamma(k,scale=1/k); res=[]
  for rho in [0.11,0.15]:
    Ey=0;Pw=0
    for w,Vd in Vc:
      f=lambda x: U.pdf(x)*Vd.expect(lambda v: v-x/rho,lb=x/rho, ub=Vd.ppf(1-1e-14))
      g=lambda x: U.pdf(x)*Vd.sf(x/rho)
      ub=rho*Vd.ppf(1-1e-14)
      Ey+=w*integrate.quad(f,0,ub,limit=200)[0]; Pw+=w*integrate.quad(g,0,ub,limit=200)[0]
    res.append((rho,Ey,Pw*1e7))
  print(k,[(r,f'{a:.3g}',f'{b:.3g}') for r,a,b in res])
