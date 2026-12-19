import numpy as np
from scipy.signal import fftconvolve

def pmf_on_grid(pdf, lo, hi, h):
    n0=int(np.floor(lo/h)); n1=int(np.ceil(hi/h))
    x=np.arange(n0,n1+1)*h
    p=pdf(x); p=np.clip(p,0,None); p/=p.sum()
    return n0,p

def wait_mean(pdfU, rangeU, pdfV, rangeV, rho, h=0.002, tol=1e-10, maxit=200000, Wmax=None):
    # T = U/rho
    pdfT=lambda t: pdfU(t*rho)
    nT0,pT=pmf_on_grid(pdfT, rangeU[0]/rho, rangeU[1]/rho, h)
    nV0,pV=pmf_on_grid(pdfV, rangeV[0], rangeV[1], h)
    # X = V - T ; index offset
    pX=fftconvolve(pV, pT[::-1]); pX=np.clip(pX,0,None); pX/=pX.sum()
    off=nV0 - (nT0+len(pT)-1)  # index of pX[0]
    xs=(off+np.arange(len(pX)))*h
    mX=(xs*pX).sum()
    if mX>=0: return np.inf
    if Wmax is None:
        # find theta: E exp(theta X)=1
        from scipy.optimize import brentq
        f=lambda th: np.log((pX*np.exp(th*xs - th*xs.max())).sum())+th*xs.max()
        th=brentq(f,1e-6,200)
        Wmax=min(40/th+xs.max()*2, 400)
    N=int(Wmax/h)+1
    w=np.zeros(N); w[0]=1.0
    grid=np.arange(N)*h
    prev=0
    for it in range(maxit):
        c=fftconvolve(w,pX)  # index j corresponds to value (j+off)*h
        c=np.clip(c,0,None)
        new=np.zeros(N)
        # j+off<=0 -> 0
        k0=-off  # index in c for value 0
        new[0]=c[:k0+1].sum()
        seg=c[k0+1:k0+N]
        new[1:1+len(seg)]=seg
        new/=new.sum()
        w=new
        m=(grid*w).sum()
        if it>10 and abs(m-prev)<tol*max(1,m): break
        prev=m
    return m, it, w[0]
