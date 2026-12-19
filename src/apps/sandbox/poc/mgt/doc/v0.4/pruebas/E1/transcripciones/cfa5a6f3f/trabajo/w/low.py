import numpy as np, scipy.stats as st
from scipy import integrate
s=0.21
c=0.06
fam = {
 'normal': st.norm(1,s),
 'gamma': st.gamma(1/s**2, scale=s**2),
 'lognorm': st.lognorm(np.sqrt(np.log(1+s**2)), scale=np.exp(-np.log(1+s**2)/2)),
 'weibull': None,
}
# weibull with CV s
from scipy.optimize import brentq
from scipy.special import gamma as G
k=brentq(lambda k: np.sqrt(G(1+2/k)/G(1+1/k)**2-1)-s,1,50); lam=1/G(1+1/k)
fam['weibull']=st.weibull_min(k,scale=lam)
# V: 0.8*0.75*g + 0.2*2*g, g lognormal CV c
def vcomp(m): return st.norm(m, c*m)
V=[(0.8,vcomp(0.75)),(0.2,vcomp(2.0))]
def ylow(rho,U):
    # E[(V-U/rho)^+]
    tot=0
    for p,Vd in V:
        f=lambda v: Vd.pdf(v)*integrate.quad(lambda u: (v-u/rho)*U.pdf(u),0,v*rho,limit=200)[0]
        lo,hi=Vd.ppf(1e-12),Vd.ppf(1-1e-12)
        tot+=p*integrate.quad(f,lo,hi,limit=200)[0]
    return tot
for n,U in fam.items():
    print(n, [f"{ylow(r,U):.3g}" for r in (0.05,0.08,0.11,0.15,0.2,0.3)], 'P(U<.35)=%.2g'%U.cdf(0.35))
