import numpy as np
from scipy import stats
from scipy.integrate import cumulative_trapezoid
class Mix:
    def __init__(s,p,A,B): s.p=p;s.A=A;s.B=B
    def pdf(s,x): return (1-s.p)*s.A.pdf(x)+s.p*s.B.pdf(x)
def first_order(U, V, rho, vmax=4.0, n=200001):
    x=np.linspace(0,vmax*rho+1e-9,n)
    F=U.cdf(x); G=cumulative_trapezoid(F,x,initial=0)
    vs=np.linspace(0,vmax,40001); fv=V.pdf(vs)
    e=np.interp(rho*vs,x,G)/rho; pw=np.interp(rho*vs,x,F)
    return np.trapezoid(e*fv,vs), np.trapezoid(pw*fv,vs)
def Ufam(name,su):
    if name=='norm': return stats.norm(1,su)
    if name=='gamma': return stats.gamma(1/su**2,scale=su**2)
    if name=='lognorm': s=np.sqrt(np.log(1+su**2)); return stats.lognorm(s,scale=np.exp(-s*s/2))
    if name=='weibull':
        from scipy.special import gamma as G
        from scipy.optimize import brentq
        k=brentq(lambda k: np.sqrt(G(1+2/k)/G(1+1/k)**2-1)-su,1,100); return stats.weibull_min(k,scale=1/G(1+1/k))
    if name=='unif': w=su*np.sqrt(3); return stats.uniform(1-w,2*w)
def Vfam(name,p,ra,c):
    a=1/((1-p)+p*ra); b=ra*a
    if name=='norm': return Mix(p,stats.norm(a,a*c),stats.norm(b,b*c))
    if name=='lognorm': return Mix(p,stats.lognorm(c,scale=a),stats.lognorm(c,scale=b))
    if name=='gamma': return Mix(p,stats.gamma(1/c**2,scale=a*c**2),stats.gamma(1/c**2,scale=b*c**2))
