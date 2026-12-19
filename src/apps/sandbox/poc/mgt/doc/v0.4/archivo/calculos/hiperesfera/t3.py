import numpy as np, sys; sys.path.insert(0,'.')
exec(open('t2.py').read().split("# nonsingularity")[0])
from link import gauss_link
E=np.eye(4)
rng=np.random.default_rng(int(sys.argv[1]))
mode=sys.argv[2]  # 'odd' : N deg1, D quadratic ; 'inv': N deg1, D deg1 (Hopf-like control)
a=rng.normal(size=4)+1j*rng.normal(size=4)
if mode=='odd':
    Qm=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)); Qm=Qm+Qm.T
    c=rng.normal()+1j*rng.normal()
    def ND(x): return x@a, np.einsum('...i,ij,...j->...',x,Qm,x)+c*np.einsum('...i,...i->...',x,x)
else:
    b=rng.normal(size=4)+1j*rng.normal(size=4)
    def ND(x): return x@a, x@b
P=rng.normal(size=(300000,4)); P/=np.linalg.norm(P,axis=1)[:,None]
N,D=ND(P); m=np.min(abs(N)**2+abs(D)**2)
def G(x,w):
    n,d=ND(x); g=n-w*d; return np.array([g.real,g.imag,x@x-1])
def jac(x,w,h=1e-7):
    return np.array([(G(x+h*e,w)-G(x-h*e,w))/(2*h) for e in E]).T
def trace(x0,w,step=3e-3,maxn=100000):
    x=x0.copy(); pts=[x.copy()]
    for i in range(maxn):
        J=jac(x,w); t=np.linalg.svd(J)[2][-1]
        if i>0 and t@tp<0: t=-t
        tp=t; y=x+step*t
        for _ in range(4): y=y-np.linalg.pinv(jac(y,w))@G(y,w)
        x=y; pts.append(x.copy())
        if i>50 and np.linalg.norm(x-x0)<step*1.5: break
    return np.array(pts)
def comps(w):
    out=[]
    for s in rng.normal(size=(150,4)):
        x=s/np.linalg.norm(s)
        for _ in range(50): x=x-np.linalg.pinv(jac(x,w))@G(x,w)
        if np.linalg.norm(G(x,w))>1e-10: continue
        x/=np.linalg.norm(x)
        if any(np.min(np.linalg.norm(c-x,axis=1))<2e-2 for c in out): continue
        out.append(trace(x,w))
    return out
A=comps(0.37+0.21j); B=comps(-0.83+0.66j)
H=sum(gauss_link(p,q) for p in A for q in B)
print(mode,sys.argv[1],"minNorm %.3g"%m,"comps",len(A),len(B),"H=%.3f"%H)
