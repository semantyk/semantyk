import numpy as np
from scipy import stats
from grid import mean_wait
from low import Epos, Mix
kU,p,a,k1,k2=20.627753,0.81983205,0.76338807,288.2018,271.4753
b=(1-p*a)/(1-p); c1,c2=1/np.sqrt(k1),1/np.sqrt(k2)
U=stats.gamma(kU,scale=1/kU); Uq=(U.ppf(1e-15),U.ppf(1-1e-15))
def comps(fam):
    if fam=='gamma': return stats.gamma(k1,scale=a/k1),stats.gamma(k2,scale=b/k2)
    if fam=='norm': return stats.norm(a,a*c1),stats.norm(b,b*c2)
    if fam=='lognorm':
        s1=np.sqrt(np.log(1+c1**2)); s2=np.sqrt(np.log(1+c2**2))
        return stats.lognorm(s1,scale=a*np.exp(-s1**2/2)),stats.lognorm(s2,scale=b*np.exp(-s2**2/2))
for fam in ['gamma','norm','lognorm']:
    V1,V2=comps(fam)
    Vcdf=lambda x: p*V1.cdf(x)+(1-p)*V2.cdf(x)
    Vq=(V1.ppf(1e-15),V2.ppf(1-1e-15))
    print(fam,f'{Epos(U.cdf,Mix([(p,V1),(1-p,V2)]),0.15):.3e}',[f'{mean_wait(U.cdf,Uq,Vcdf,Vq,r,0.004)[0]:.5g}' for r in [0.3,0.35,0.4,0.5,0.6,0.8,0.9]],flush=True)
