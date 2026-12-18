import numpy as np, pandas as pd
from scipy import stats, integrate
u=pd.read_csv('../muestra_u.csv').u.values; v=pd.read_csv('../muestra_v.csv').v.values
u=u/u.mean(); v=v/v.mean()
vl=v[v<1.5]; vh=v[v>1.5]; p=len(vh)/len(v)
def Ufam(name):
    if name=='norm': m,s=stats.norm.fit(u); return stats.norm(1,s)
    if name=='gamma': k,_,sc=stats.gamma.fit(u,floc=0); return stats.gamma(k,scale=1/k)
    if name=='lognorm': s,_,sc=stats.lognorm.fit(u,floc=0); return stats.lognorm(s,scale=np.exp(-s*s/2))
    if name=='invgauss': mu,_,sc=stats.invgauss.fit(u,floc=0); return stats.invgauss(mu,scale=1/mu)
def Vcomp(name,x):
    if name=='norm': return stats.norm(*stats.norm.fit(x))
    if name=='gamma': return stats.gamma(*stats.gamma.fit(x,floc=0))
    if name=='lognorm': return stats.lognorm(*stats.lognorm.fit(x,floc=0))
def ylow(rho,U,V):
    # E[(V-U/rho)^+] = int P(V - U/rho > t) dt = int_0^inf F_U(rho*(v)) ... compute E over V of E[(v-U/rho)^+]
    # E[(v-U/rho)^+] = int_0^{rho v} F_U(x) dx / rho
    vs=np.linspace(V.ppf(1e-12),V.ppf(1-1e-12),4001); pdf=V.pdf(vs)
    g=[]
    for vv in vs:
        xs=np.linspace(0,rho*vv,400); g.append(np.trapezoid(U.cdf(xs),xs)/rho)
    return np.trapezoid(pdf*np.array(g),vs)
for un in ['norm','gamma','lognorm','invgauss']:
  U=Ufam(un)
  for vn in ['norm','gamma','lognorm']:
    Vh=Vcomp(vn,vh)
    r=[p*ylow(rho,U,Vh) for rho in (0.11,0.15)]
    print(un,vn,['%.3g'%x for x in r], '%.3g'%(p*ylow(0.3,U,Vh)))
