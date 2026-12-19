import numpy as np, pandas as pd, sys
sys.path.insert(0,'/tmp/e1/c2b2dc7d4/w')
from scipy import stats, integrate
from q import mean_wait
from model import ln, gm, make
u=pd.read_csv('/tmp/e1/c2b2dc7d4/muestra_u.csv').u.values
v=pd.read_csv('/tmp/e1/c2b2dc7d4/muestra_v.csv').v.values
ZONA=[0.3,0.35,0.4,0.45,0.5,0.55,0.6,0.65,0.7,0.75,0.8]
HI={0.9:1.2484,0.92:1.616,0.94:2.2719,0.95:2.7695}
SD={0.9:0.0040,0.92:0.0045,0.94:0.0052,0.95:0.0058}
def comp(m,c,fam):
    return ln(m,c) if fam=='ln' else (gm(m,c) if fam=='gm' else stats.norm(m,c*m))
def pfrom(t): k,mlo,mhi,c1,c2=t; return (1-mlo)/(mhi-mlo)
def nll_samples(t,vfam='ln'):
    k,mlo,mhi,c1,c2=t; p=pfrom(t)
    if not(0<p<1) or min(c1,c2,k)<=0: return 1e12
    a=-stats.gamma.logpdf(u,k,scale=1/k).sum()
    b=-np.log((1-p)*comp(mlo,c1,vfam).pdf(v)+p*comp(mhi,c2,vfam).pdf(v)).sum()
    return a+b
def low(t,rho,vfam='ln'):
    # single-step approx: Pwait, y
    k,mlo,mhi,c1,c2=t; p=pfrom(t)
    th=1/k
    FU=lambda x: stats.gamma.cdf(x,k,scale=th)
    IFU=lambda x: x*stats.gamma.cdf(x,k,scale=th)-k*th*stats.gamma.cdf(x,k+1,scale=th)
    P=0;Y=0
    for w,m,c in ((1-p,mlo,c1),(p,mhi,c2)):
        D=comp(m,c,vfam); lo_,hi_=D.ppf(1e-14),D.ppf(1-1e-14)
        P+=w*integrate.quad(lambda x: D.pdf(x)*FU(rho*x),lo_,hi_,limit=200,epsabs=0,epsrel=1e-10)[0]
        Y+=w*integrate.quad(lambda x: D.pdf(x)*IFU(rho*x)/rho,lo_,hi_,limit=200,epsabs=0,epsrel=1e-10)[0]
    return P,Y
def ywait(t,rho,vfam='ln',h=0.004):
    k,mlo,mhi,c1,c2=t; p=pfrom(t)
    V=make(k=k,p=p,mlo=mlo,mhi=mhi,c1=c1,c2=c2,vfam=vfam)
    W={0.3:4,0.35:4,0.4:5,0.45:5,0.5:6,0.55:8,0.6:10,0.65:12,0.7:15,0.75:18,0.8:22,0.9:45,0.92:55,0.94:70,0.95:85}.get(rho,30)
    m,p0,it=mean_wait(*V[:2],*V[2:],rho,h=h,Wmax=W,tol=1e-14,maxit=50000)
    return m
_xg,_wg=np.polynomial.legendre.leggauss(400)
def low(t,rho,vfam='ln'):
    k,mlo,mhi,c1,c2=t; p=pfrom(t); th=1/k
    P=0;Y=0
    for w,m,c in ((1-p,mlo,c1),(p,mhi,c2)):
        D=comp(m,c,vfam); a,b=D.ppf(1e-13),D.ppf(1-1e-13)
        x=(b-a)/2*_xg+(a+b)/2; ww=_wg*(b-a)/2*D.pdf(x)
        z=rho*x; F=stats.gamma.cdf(z,k,scale=th); F1=stats.gamma.cdf(z,k+1,scale=th)
        P+=w*(ww*F).sum(); Y+=w*(ww*(z*F-k*th*F1)/rho).sum()
    return P,Y
