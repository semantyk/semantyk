import numpy as np
from scipy.signal import fftconvolve
def wait_mean(rho, updf, vpdf, dx=0.002, tol=1e-12, maxit=200000, L=None):
    # updf, vpdf: functions giving density on grid (vectorized), support positive
    # A = U/rho
    gv = np.arange(0, 4, dx); pv = vpdf(gv); pv/=pv.sum()
    amax = 3.0/rho
    ga = np.arange(0, amax, dx); pa = updf(ga*rho)*rho; pa/=pa.sum()
    # X = V - A ; pmf on offsets
    px = fftconvolve(pv, pa[::-1]); px[px<0]=0; px/=px.sum()
    off = -(len(pa)-1)  # index 0 corresponds to x = off*dx
    EW_guess = 1
    if L is None:
        L = int(max(20, 40*rho/(1-rho)) /dx)
    w = np.zeros(L); w[0]=1.0
    xs = np.arange(L)*dx
    prev=0
    for it in range(maxit):
        c = fftconvolve(w, px)  # index j -> value (j+off)
        n0 = -off  # index in c of value 0
        new = np.zeros(L)
        new[0] = c[:n0+1].sum()
        seg = c[n0+1:n0+L]
        new[1:1+len(seg)] = seg
        new[new<0]=0; new/=new.sum()
        m = (new*xs).sum()
        if it>10 and abs(m-prev) < tol*(1+m): 
            w=new; break
        prev=m; w=new
    return m, it
