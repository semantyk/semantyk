import numpy as np, scipy.stats as st
from scipy.signal import fftconvolve
def pdf_grid(dist, x):
    return dist.pdf(x)
def mean_wait(rho, Ud, Vparts, h=0.004, Wmax=None, tol=1e-10, maxit=200000):
    # Vparts list of (w, dist)
    # grid for V
    vmax = max(d.ppf(1-1e-13) for w,d in Vparts)
    vg = np.arange(0, vmax+h, h)
    fv = sum(w*d.pdf(vg) for w,d in Vparts)*h
    # U/rho
    umax = Ud.ppf(1-1e-13)/rho; umin=Ud.ppf(1e-15)/rho
    ug = np.arange(0, umax+h, h)
    fu = Ud.pdf(ug*rho)*rho*h
    fu/=fu.sum(); fv/=fv.sum()
    # X = V - A; index offset: X grid = (i - len(ug)+1)*h
    fx = fftconvolve(fv, fu[::-1]); fx=np.maximum(fx,0); fx/=fx.sum()
    off = len(ug)-1  # index of X=0
    EX = ((np.arange(len(fx))-off)*h*fx).sum()
    VX = (((np.arange(len(fx))-off)*h)**2*fx).sum()-EX**2
    if Wmax is None:
        Wmax = max(10, 40*VX/(2*abs(EX)))
    n = int(Wmax/h)+1
    g = np.zeros(n); g[0]=1.0
    # cache FFT? use direct fftconvolve each iteration; accelerate by doubling? simple iterate
    prev=None
    for it in range(maxit):
        c = fftconvolve(g, fx)
        c = np.maximum(c,0)
        # c index j corresponds to w = (j-off)*h
        neg = c[:off].sum()
        g2 = c[off:off+n].copy(); g2[0]+=neg
        g2/=g2.sum()
        m = (np.arange(n)*h*g2).sum()
        g=g2
        if prev is not None and abs(m-prev)<tol*max(m,1e-12) and it>20: break
        prev=m
    return m, it, EX, VX
