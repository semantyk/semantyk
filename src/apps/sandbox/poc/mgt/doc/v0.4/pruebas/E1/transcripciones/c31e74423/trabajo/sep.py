import numpy as np, sys, time
from scipy.optimize import minimize
N = 17
I, J = np.triu_indices(N, 1); P = len(I)
CX = np.array([.5,-.5,-.5,.5]); CY = np.array([.5,.5,-.5,-.5])
def verts(x,y,t):
    c=np.cos(t)[:,None]; s=np.sin(t)[:,None]
    VX = x[:,None] + CX*c - CY*s
    VY = y[:,None] + CX*s + CY*c
    return VX, VY, c, s
def energy(w, s, mu_c=1.0):
    # w: x(N) y(N) t(N) psi(P) off(P)
    x=w[:N]; y=w[N:2*N]; t=w[2*N:3*N]; ps=w[3*N:3*N+P]; of=w[3*N+P:]
    VX,VY,c,sn = verts(x,y,t)
    gVX=np.zeros_like(VX); gVY=np.zeros_like(VY)
    E=0.0; gs=0.0
    # container
    a=np.maximum(-VX,0); b=np.maximum(VX-s,0); E+=np.sum(a*a+b*b); gVX+=-2*a+2*b; gs-=2*b.sum()
    a=np.maximum(-VY,0); b=np.maximum(VY-s,0); E+=np.sum(a*a+b*b); gVY+=-2*a+2*b; gs-=2*b.sum()
    nx=np.cos(ps)[:,None]; ny=np.sin(ps)[:,None]
    pa = nx*VX[I]+ny*VY[I] - of[:,None]   # want <=0
    pb = of[:,None] - (nx*VX[J]+ny*VY[J]) # want <=0
    va=np.maximum(pa,0); vb=np.maximum(pb,0)
    E+=np.sum(va*va)+np.sum(vb*vb)
    ga=2*va; gb=2*vb
    gpsi = np.sum(ga*(-ny*VX[I]+nx*VY[I]),1) - np.sum(gb*(-ny*VX[J]+nx*VY[J]),1)
    gof = -ga.sum(1) + gb.sum(1)
    np.add.at(gVX, I, ga*nx); np.add.at(gVY, I, ga*ny)
    np.add.at(gVX, J, -gb*nx); np.add.at(gVY, J, -gb*ny)
    gx=gVX.sum(1); gy=gVY.sum(1)
    # dV/dt: dVX = -CX s - CY c ; dVY = CX c - CY s
    gt = np.sum(gVX*(-CX*sn-CY*c) + gVY*(CX*c-CY*sn),1)
    return E, np.concatenate([gx,gy,gt,gpsi,gof]), gs
def init_sep(z):
    x=z[:N]; y=z[N:2*N]
    dx=x[J]-x[I]; dy=y[J]-y[I]
    ps=np.arctan2(dy,dx)
    of=np.cos(ps)*(x[I]+x[J])/2+np.sin(ps)*(y[I]+y[J])/2
    return np.concatenate([z,ps,of])
def relax(w,s,iters=20000):
    r=minimize(lambda v: energy(v,s)[:2], w, jac=True, method='L-BFGS-B', options={'maxiter':iters,'ftol':1e-20,'gtol':1e-14,'maxcor':30})
    return r.x, r.fun
def soft(w,s,mu,iters=20000):
    def f(v):
        E,g,gs=energy(v[:-1],v[-1]); return v[-1]+mu*E, np.concatenate([mu*g,[1+mu*gs]])
    r=minimize(f,np.concatenate([w,[s]]),jac=True,method='L-BFGS-B',options={'maxiter':iters,'ftol':1e-20,'gtol':1e-12,'maxcor':30})
    return r.x[:-1], r.x[-1]
def run_soft(w,s,mus=(10,100,1e3,1e4,1e5,1e6,1e7,1e8)):
    for mu in mus: w,s=soft(w,s,mu)
    return w,s
def tofinal(w):
    return w[:3*N]
