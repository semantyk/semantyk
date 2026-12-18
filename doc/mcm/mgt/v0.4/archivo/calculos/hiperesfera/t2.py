import numpy as np, sys; sys.path.insert(0,'.')
from link import *
def ND(x):
    x1,x2,x3,x4=x[...,0],x[...,1],x[...,2],x[...,3]
    return x1+1j*x2+x4, x1**2+x2**2+x3**2
# nonsingularity
rng=np.random.default_rng(1); P=rng.normal(size=(2000000,4)); P/=np.linalg.norm(P,axis=1)[:,None]
N,D=ND(P); print("min |N|^2+D^2 on sample:",np.min(abs(N)**2+D**2))
E=np.eye(4); 
for k in range(4):
  for s in [1,-1]:
    n,d=ND(s*E[k]); print(s,"e%d"%(k+1),"->", "inf" if d==0 else n/d)
print("odd:",np.allclose(ND(-P[:5])[0]/ND(-P[:5])[1], -ND(P[:5])[0]/ND(P[:5])[1]))
# trace preimage of w: G(x)= N - w D =0, |x|=1
def G(x,w):
    n,d=ND(x); g=n-w*d; return np.array([g.real,g.imag,x@x-1])
def jac(x,w,h=1e-7):
    return np.array([(G(x+h*e,w)-G(x-h*e,w))/(2*h) for e in E]).T
def trace(x0,w,step=2e-3,maxn=200000):
    x=x0.copy(); pts=[x.copy()]
    for i in range(maxn):
        J=jac(x,w); t=np.linalg.svd(J)[2][-1]
        if i>0 and t@tp<0: t=-t
        tp=t; y=x+step*t
        for _ in range(5):
            J=jac(y,w); y=y-np.linalg.pinv(J)@G(y,w)
        x=y; pts.append(x.copy())
        if i>50 and np.linalg.norm(x-x0)<step*1.5: break
    return np.array(pts)
def seeds(w,n=400):
    out=[]
    for s in rng.normal(size=(n,4)):
        x=s/np.linalg.norm(s)
        for _ in range(60): x=x-np.linalg.pinv(jac(x,w))@G(x,w)
        if np.linalg.norm(G(x,w))<1e-10: out.append(x/np.linalg.norm(x))
    return np.array(out)
def components(w):
    S=seeds(w); comps=[]
    for s in S:
        if any(np.min(np.linalg.norm(c-s,axis=1))<1e-2 for c in comps): continue
        comps.append(trace(s,w))
    return comps
for w in [0.3+0.4j, -0.7+1.2j]:
    C=components(w); print("w",w,"components",len(C),[len(c) for c in C])
    globals().setdefault('allC',[]).append(C)
A,B=allC
tot=sum(gauss_link(a,b) for a in A for b in B); print("f1 Hopf invariant ~",tot)
