import numpy as np
from scipy import stats, integrate
def ylow(k,p,b,c1,c2,rho):
    Ud=stats.gamma(k,scale=1/k); a=(1-p*b)/(1-p)
    tot=0;pw=0
    for w,m,c in [(1-p,a,c1),(p,b,c2)]:
        s=np.sqrt(np.log(1+c*c)); Vd=stats.lognorm(s,scale=m*np.exp(-s*s/2))
        r,_=integrate.quad(lambda t: Ud.cdf(t)*Vd.sf(t/rho),0,3,limit=400,points=[rho*m])
        r2,_=integrate.quad(lambda t: Ud.cdf(t)*Vd.pdf(t/rho)/rho,0,3,limit=400,points=[rho*m])
        tot+=w*r/rho; pw+=w*r2
    return tot,pw
for args in [(19.8,0.175,2.096,0.059,0.062),(19.2,0.18,2.074,0.059,0.060),(18.4,0.185,2.052,0.059,0.062)]:
    print(args,[ (rho,'%.3g'%ylow(*args,rho)[0],'%.3g'%(1e7*ylow(*args,rho)[1])) for rho in [0.11,0.15]])
