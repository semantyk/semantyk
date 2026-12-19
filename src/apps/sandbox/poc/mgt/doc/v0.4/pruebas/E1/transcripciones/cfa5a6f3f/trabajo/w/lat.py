import numpy as np
from scipy.signal import fftconvolve
def pmf_from_pdf(pdf, dx, xmax):
    g=np.arange(0,xmax,dx); p=pdf(g); p=np.nan_to_num(p); p[p<0]=0; return p/p.sum()
def pmf_from_samples(x, dx):
    idx=np.round(np.asarray(x)/dx).astype(int); p=np.bincount(idx).astype(float); return p/p.sum()
def wait_mean(rho, pu, pv, dx, tol=1e-10, maxit=100000):
    # pu: pmf of U on grid k*dx ; A=U/rho -> need pmf of A on grid: rescale
    ga = np.arange(len(pu))*dx/rho
    na = int(np.ceil(ga[-1]/dx))+2
    pa = np.zeros(na)
    # linear split to keep mean
    pos=ga/dx; i0=np.floor(pos).astype(int); fr=pos-i0
    np.add.at(pa,i0,pu*(1-fr)); np.add.at(pa,i0+1,pu*fr)
    px = fftconvolve(pv, pa[::-1]); px[px<1e-300]=0; px/=px.sum()
    off = -(len(pa)-1)
    nz=np.nonzero(px>1e-20)[0]; px=px[nz[0]:nz[-1]+1]; off+=nz[0]
    mu=(px*(np.arange(len(px))+off)).sum()*dx
    var=(px*((np.arange(len(px))+off)*dx)**2).sum()-mu**2
    if mu>=0: return np.inf,0
    theta=2*(-mu)/var
    L=int((30/theta + 10)/dx)
    xs=np.arange(L)*dx
    w=np.exp(-theta*xs); w/=w.sum()
    n0=-off
    prev=-1
    for it in range(maxit):
        c=fftconvolve(w,px)
        new=np.empty(L)
        if n0>=0:
            new[0]=c[:n0+1].sum(); seg=c[n0+1:n0+L]
        else:
            new[0]=0; seg=c[0:L-1]  # all shift positive (never happens here)
        new[1:]=0; new[1:1+len(seg)]=seg
        new[new<0]=0; new/=new.sum()
        m=(new*xs).sum()
        w=new
        if abs(m-prev)<tol*(1+m) and it>5: break
        prev=m
    return m,it
