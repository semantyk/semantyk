import numpy as np
from scipy import stats
from scipy.signal import fftconvolve
def pmf_on_grid(cdf, lo, hi, h):
    # grid points i*h for i in [floor(lo/h), ceil(hi/h)]; mass of bin [x-h/2, x+h/2]
    i0=int(np.floor(lo/h)); i1=int(np.ceil(hi/h))
    x=np.arange(i0,i1+1)*h
    edges=np.concatenate([x-h/2,[x[-1]+h/2]])
    F=cdf(edges); pm=np.diff(F); pm=np.clip(pm,0,None)
    return i0, pm
def X_pmf(Ucdf, Uq, Vcdf, Vq, rho, h):
    # A=U/rho
    iA,pA=pmf_on_grid(lambda t: Ucdf(t*rho), Uq[0]/rho, Uq[1]/rho, h)
    iV,pV=pmf_on_grid(Vcdf, Vq[0], Vq[1], h)
    pX=fftconvolve(pV,pA[::-1]); pX=np.clip(pX,0,None)
    iX=iV-(iA+len(pA)-1)
    pX/=pX.sum()
    return iX,pX
def mean_wait(Ucdf,Uq,Vcdf,Vq,rho,h=0.002,tol=1e-12,maxit=200000,Wmax=None):
    iX,pX=X_pmf(Ucdf,Uq,Vcdf,Vq,rho,h)
    # Lindley iteration on W pmf over [0, M]
    if Wmax is None: Wmax=20+4/(1-rho)
    M=int(Wmax/h)
    w=np.zeros(M+1); w[0]=1.0
    xs=np.arange(M+1)*h
    prev=0
    iXmax=iX+len(pX)-1
    for it in range(maxit):
        c=fftconvolve(w,pX)  # index j corresponds to value (j+iX)*h
        c=np.clip(c,0,None)
        nw=np.zeros(M+1)
        # indices with value<=0 -> 0
        j0=-iX  # index where value=0
        nw[0]=c[:j0+1].sum()
        tail=c[j0+1:j0+1+M]
        nw[1:1+len(tail)]=tail
        # mass beyond M lumped at M (should be negligible)
        nw[M]+=c[j0+1+M:].sum()
        w=nw
        m=(w*xs).sum()
        if it>10 and abs(m-prev)<tol*max(m,1e-30) : break
        prev=m
    return m, it, w[M]
