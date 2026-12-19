import numpy as np
from scipy import stats
from scipy.signal import fftconvolve
def pmf_on_grid(cdf, lo, hi, h):
    # cell-centered: mass of [x-h/2,x+h/2] at x = i*h
    i0=int(np.floor(lo/h)); i1=int(np.ceil(hi/h))
    x=np.arange(i0,i1+1)*h
    m=cdf(x+h/2)-cdf(x-h/2); m=np.clip(m,0,None)
    return i0, m/m.sum()
def mean_wait(Vcdf, Vrange, Ucdf, Urange, rho, h=0.001, tol=1e-11, maxit=200000, Wmax=None):
    iv,pv=pmf_on_grid(Vcdf,*Vrange,h)
    # A=U/rho, cdf_A(a)=Ucdf(a*rho)
    ia,pa=pmf_on_grid(lambda a: Ucdf(a*rho), Urange[0]/rho, Urange[1]/rho, h)
    # X = V - A
    px=fftconvolve(pv,pa[::-1]); px=np.clip(px,0,None); px/=px.sum()
    ix=iv-(ia+len(pa)-1)  # index of px[0]
    if Wmax is None:
        Wmax=max(5, 40*(1.0)/(1-rho)) if rho<1 else 50
    n=int(Wmax/h)+1
    w=np.zeros(n); w[0]=1.0
    grid=np.arange(n)*h
    prev=0
    # iterate
    it=0
    while it<maxit:
        c=fftconvolve(w,px)  # index k corresponds to value (k+ix)*h
        new=np.zeros(n)
        k0=ix
        # values index j = k+ix
        js=np.arange(len(c))+ix
        neg=js<=0
        new[0]=c[neg].sum()
        pos=~neg
        jp=js[pos]; cp=c[pos]
        keep=jp<n
        new[jp[keep]]=cp[keep]
        new[-1]+=cp[~keep].sum()
        new=np.clip(new,0,None); new/=new.sum()
        m=(new*grid).sum()
        w=new; it+=1
        if abs(m-prev)<tol*max(1,m) and it>20: break
        prev=m
    return m, w[0], it
