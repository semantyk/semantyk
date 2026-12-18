import numpy as np, scipy.stats as st
from scipy import integrate
from scipy.optimize import brentq
from scipy.special import gamma as G
def Vmix(kind,c=0.06,p=0.2,m1=0.75,m2=2.0):
    if kind=='norm': comps=[(1-p,st.norm(m1,c*m1)),(p,st.norm(m2,c*m2))]
    elif kind=='gamma': k=1/c**2; comps=[(1-p,st.gamma(k,scale=m1/k)),(p,st.gamma(k,scale=m2/k))]
    elif kind=='lognorm': sg=np.sqrt(np.log(1+c*c)); comps=[(1-p,st.lognorm(sg,scale=m1*np.exp(-sg*sg/2))),(p,st.lognorm(sg,scale=m2*np.exp(-sg*sg/2)))]
    return comps
def stats_low(rho,U,V):
    pw=0; ew=0
    for p,Vd in V[1:]:   # only hi comp matters
        lo,hi=Vd.ppf(1e-14),Vd.ppf(1-1e-14)
        pw+=p*integrate.quad(lambda v: Vd.pdf(v)*U.cdf(v*rho),lo,hi,limit=400,points=[Vd.mean()])[0]
        ew+=p*integrate.quad(lambda v: Vd.pdf(v)*integrate.quad(lambda u:(v-u/rho)*U.pdf(u),0,v*rho,limit=200)[0],lo,hi,limit=400)[0]
    return pw,ew
def Ufams(s):
    d={'normal':st.norm(1,s),'gamma':st.gamma(1/s**2,scale=s**2),
       'lognorm':st.lognorm(np.sqrt(np.log(1+s**2)),scale=np.exp(-np.log(1+s**2)/2))}
    k=brentq(lambda k: np.sqrt(G(1+2/k)/G(1+1/k)**2-1)-s,1,50); d['weibull']=st.weibull_min(k,scale=1/G(1+1/k))
    return d
N=1e7
for s in (0.21,):
  for vk in ('norm','gamma','lognorm'):
    V=Vmix(vk)
    for n,U in Ufams(s).items():
        r=[stats_low(rho,U,V) for rho in (0.05,0.08,0.11,0.15)]
        print(vk,n,' '.join(f"N*pw={N*a:.3g} y={b:.3g}" for a,b in r))
