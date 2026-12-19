import numpy as np
from scipy import stats
def spitzer_normal(su,p,a,sa,b,sb,rho,nmax=200000,tol=1e-14):
    tot=0.0
    for n in range(1,nmax+1):
        k=np.arange(n+1)
        wk=stats.binom.pmf(k,n,p)
        mu=k*b+(n-k)*a-n/rho
        sd=np.sqrt(k*sb**2+(n-k)*sa**2+n*(su/rho)**2)
        z=mu/sd
        e=mu*stats.norm.cdf(z)+sd*stats.norm.pdf(z)
        term=(wk*e).sum()/n
        tot+=term
        if term<tol*max(tot,1e-300) and n>20: break
    return tot,n
