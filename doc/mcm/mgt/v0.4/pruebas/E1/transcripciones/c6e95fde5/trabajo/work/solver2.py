import numpy as np
from scipy.signal import fftconvolve
from scipy.optimize import brentq
_cache={}
def grid_pmf(pdf,lo,hi,h):
    n0=int(np.floor(lo/h)); n1=int(np.ceil(hi/h)); x=np.arange(n0,n1+1)*h
    p=np.clip(pdf(x),0,None); return n0,p/p.sum()
def wait_mean(pdfU,rU,pdfV,rV,rho,h,tol=1e-12,maxit=100000,key=None):
    nT0,pT=grid_pmf(lambda t:pdfU(t*rho),rU[0]/rho,rU[1]/rho,h)
    nV0,pV=grid_pmf(pdfV,rV[0],rV[1],h)
    pX=np.clip(fftconvolve(pV,pT[::-1]),0,None); pX/=pX.sum()
    off=nV0-(nT0+len(pT)-1); xs=(off+np.arange(len(pX)))*h
    if (xs*pX).sum()>=0: return np.inf
    xm=xs.max()
    f=lambda th: np.log((pX*np.exp(th*(xs-xm))).sum())+th*xm
    th=brentq(f,1e-6,500)
    N=int(min(45/th+2*xm,500)/h)+1
    k=(key,rho,h)
    if k in _cache and len(_cache[k])>=1:
        w0=_cache[k]; w=np.zeros(N); n=min(N,len(w0)); w[:n]=w0[:n]; w/=w.sum()
    else:
        w=np.zeros(N); w[0]=1
    grid=np.arange(N)*h; prev=-1; k0=-off
    hist=[]
    for it in range(maxit):
        c=fftconvolve(w,pX)
        new=np.empty(N); new[0]=max(c[:k0+1].sum(),0)
        seg=c[k0+1:k0+N]; new[1:1+len(seg)]=seg
        if len(seg)<N-1: new[1+len(seg):]=0
        new=np.clip(new,0,None); new/=new.sum(); w=new
        m=(grid*w).sum(); hist.append(m)
        if it>5 and abs(m-prev)<tol*max(1,m): break
        prev=m
    # Aitken-like extrapolation on geometric tail
    if len(hist)>3:
        d1=hist[-1]-hist[-2]; d2=hist[-2]-hist[-3]
        if d2!=0 and 0<d1/d2<1: m=hist[-1]+d1*(d1/d2)/(1-d1/d2)
    _cache[k]=w
    return m
