import numpy as np
from opt2 import *
from scipy.optimize import minimize
r2=np.sqrt(2)
def design(s,g):
    X=[];Y=[];TT=[]
    for i in range(3):
        for j in range(3-i):
            X+=[i+0.5, s-i-0.5]; Y+=[j+0.5, s-j-0.5]; TT+=[0,0]
    v=s/r2
    for u in [-0.707,0.707,2.1,-2.1]:
        X.append((u+v)/r2); Y.append((v-u)/r2); TT.append(np.pi/4)
    X.append(0.6);Y.append(s-0.6);TT.append(0.3)
    return np.array(X+Y+TT,float)
for s in [4.70,4.68,4.66]:
    z=design(s,0)
    r=minimize(lambda q: energy(q,s)[:2], z, jac=True, method='L-BFGS-B', options={'maxiter':5000,'ftol':1e-18,'gtol':1e-14})
    z=r.x; print(s, r.fun)
    # report pairwise overlaps
    x,y,t=z[:N],z[N:2*N],z[2*N:]
    print(np.round(x,2));print(np.round(y,2));print(np.round(np.degrees(t),1))
    dx=x[I]-x[J]; dy=y[I]-y[J]; tA=t[I]; tB=t[J]
    PH=np.stack([tA,tA+np.pi/2,tB,tB+np.pi/2]); OTH=np.stack([tB,tB,tA,tA])
    O=0.5+h(OTH-PH)-np.abs(dx*np.cos(PH)+dy*np.sin(PH)); d=O.min(0)
    for q in np.argsort(-d)[:6]: print(I[q],J[q],round(d[q],4))
    hh=h(t); print('wall', np.round(np.maximum.reduce([hh-x,hh-y,x+hh-s,y+hh-s]).max(),4))
