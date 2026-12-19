import numpy as np
from scipy import stats, integrate
# E[(V - U/rho)^+] = sum over V comps: E over V of E[(V-U/rho)^+]
def Epos(Ucdf_partial, Vdist, rho):
    # E[(v - U/rho)^+] = int_0^{rho v} P(U<=t)/rho dt  (since (v-U/rho)^+ = int_{U/rho}^{v} ds)
    # = int_0^v P(U <= rho s) ds
    def inner(v):
        return integrate.quad(lambda s: Ucdf_partial(rho*s), 0, v, limit=200)[0]
    return integrate.quad(lambda v: Vdist.pdf(v)*inner(v), Vdist.ppf(1e-12), Vdist.ppf(1-1e-15), limit=200)[0]
class Mix:
    def __init__(s,comps): s.c=comps
    def pdf(s,x): return sum(w*d.pdf(x) for w,d in s.c)
    def ppf(s,q): return min(d.ppf(q) for w,d in s.c) if q<0.5 else max(d.ppf(q) for w,d in s.c)
if __name__=="__main__":
  import sys
  for uname,U in [('norm.21',stats.norm(1,0.21)),('gamma21',stats.gamma(21.26,scale=1/21.26)),('lognorm',stats.lognorm(0.22,scale=np.exp(-0.22**2/2))),('weib5',stats.weibull_min(5.06,scale=1/stats.weibull_min(5.06).mean())),('norm.20',stats.norm(1,0.20)),('norm.22',stats.norm(1,0.22))]:
   for c in [0.06]:
     V=Mix([(0.8,stats.norm(0.75,0.75*c)),(0.2,stats.norm(2.0,2.0*c))])
     print(uname,c,[f'{Epos(U.cdf,V,r):.3e}' for r in [0.11,0.15,0.2,0.3]])
