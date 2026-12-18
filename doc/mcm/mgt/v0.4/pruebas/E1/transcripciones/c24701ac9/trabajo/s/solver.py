import numpy as np
from scipy import stats
from scipy.integrate import cumulative_trapezoid

def make_V(p,a,b,cv,fam='lognorm',cvb=None):
    comps=[]
    for w,m,c in [(p,a,cv),(1-p,b,cv if cvb is None else cvb)]:
        if fam=='lognorm':
            s=np.sqrt(np.log(1+c**2)); comps.append((w,stats.lognorm(s,scale=m/np.exp(s*s/2))))
        elif fam=='gamma':
            k=1/c**2; comps.append((w,stats.gamma(k,scale=m/k)))
        elif fam=='norm':
            comps.append((w,stats.norm(m,m*c)))
    return comps

def Vgrid(comps,n=4000):
    lo=max(min(c.ppf(1e-12) for w,c in comps),0); hi=max(c.isf(1e-14) for w,c in comps)
    x=np.linspace(lo,hi,n); dx=x[1]-x[0]
    pdf=sum(w*c.pdf(x) for w,c in comps)
    return x,pdf*dx

def X_pmf(Ud,comps,rho,h):
    vx,vw=Vgrid(comps)
    xmin=vx[0]-Ud.isf(1e-15)/rho; xmax=vx[-1]
    edges=(np.arange(np.floor(xmin/h),np.ceil(xmax/h)+2)-0.5)*h
    F=(vw[:,None]*Ud.sf(rho*(vx[:,None]-edges[None,:]))).sum(0)
    pm=np.clip(np.diff(F),0,None); pm/=pm.sum()
    return int(np.floor(xmin/h)),pm

def mean_wait(Ud,comps,rho,h=0.01,L=None,tol=1e-11,maxit=100000,Vd=None):
    k0,pm=X_pmf(Ud,comps,rho,h)
    if L is None: L=int((6+12/(1-rho))/h)
    n=len(pm); N=1<<int(np.ceil(np.log2(L+n)))
    P=np.fft.rfft(pm,N)
    w=np.zeros(L); w[0]=1.0
    ar=np.arange(L)*h; m_old=-1
    # conv index j -> lattice value j+k0 ; we need j+k0 in [0,L)
    j0=-k0  # index j with value 0
    for it in range(maxit):
        c=np.fft.irfft(np.fft.rfft(w,N)*P,N)
        new=c[j0:j0+L].copy()
        new[0]=c[:j0+1].sum()
        new[-1]+=c[j0+L:L+n-1].sum()
        w=np.clip(new,0,None)
        if it%25==0:
            m=(w*ar).sum()
            if abs(m-m_old)<=tol*max(m,1e-12): break
            m_old=m
    return (w*ar).sum(),w

def low_y(Ud,comps,rho):
    vx,vw=Vgrid(comps,20000)
    s=np.linspace(0,rho*vx[-1],40001)
    I=cumulative_trapezoid(Ud.cdf(s),s,initial=0)
    return float((vw*np.interp(rho*vx,s,I)).sum()/rho)

def W(Ud,comps,rho,h=0.01):
    return mean_wait(Ud,comps,rho,h)[0]
