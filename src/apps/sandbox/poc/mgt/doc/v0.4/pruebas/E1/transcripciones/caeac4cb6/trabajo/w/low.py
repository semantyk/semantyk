import numpy as np
from scipy import stats, integrate
# V components
def Vcomps(kind, cv=0.06, p=0.2, a=0.75, b=2.0):
    if kind=='ln':
        s=np.sqrt(np.log(1+cv**2))
        return [(1-p, stats.lognorm(s, scale=a/np.sqrt(1+cv**2))),(p, stats.lognorm(s, scale=b/np.sqrt(1+cv**2)))]
    if kind=='g':
        k=1/cv**2
        return [(1-p, stats.gamma(k, scale=a/k)),(p, stats.gamma(k, scale=b/k))]
    if kind=='n':
        return [(1-p, stats.norm(a,a*cv)),(p, stats.norm(b,b*cv))]
Ucands={'norm':stats.norm(1,0.2),'gamma25':stats.gamma(25,scale=1/25),'lognorm':stats.lognorm(np.sqrt(np.log(1.04)),scale=1/np.sqrt(1.04)),
 'weib':None,'unif':stats.uniform(1-0.2*np.sqrt(3),0.4*np.sqrt(3)), 'normtrunc0':None}
from scipy.optimize import brentq
from scipy.special import gamma as G
k=brentq(lambda k: np.sqrt(G(1+2/k)/G(1+1/k)**2-1)-0.2,1,20)
Ucands['weib']=stats.weibull_min(k,scale=1/G(1+1/k))
del Ucands['normtrunc0']
def ylow(Ud,comps,rho):
    tot=0;pw=0
    for w,Vd in comps:
        # E[(rho V - U)^+] = int over u of P(rhoV>u)... = int_0^inf F_U(x) ... use: E[(Z-U)^+]=int F_U(t) P(Z>t) dt
        f=lambda t: Ud.cdf(t)*Vd.sf(t/rho)
        r,_=integrate.quad(f,0,5,limit=400,points=[rho*0.75,rho*2.0])
        tot+=w*r/rho
        g=lambda t: Ud.cdf(t)*Vd.pdf(t/rho)/rho
        r2,_=integrate.quad(g,0,5,limit=400,points=[rho*0.75,rho*2.0])
        pw+=w*r2
    return tot,pw
for vk in ['ln','g','n']:
  for name,Ud in Ucands.items():
    out=[]
    for rho in [0.11,0.15,0.3]:
        y,p=ylow(Ud,Vcomps(vk),rho); out.append(f'{rho}: y={y:.3g} Pw={p:.3g} N={p*1e7:.3g}')
    print(vk,name,' | '.join(out))
