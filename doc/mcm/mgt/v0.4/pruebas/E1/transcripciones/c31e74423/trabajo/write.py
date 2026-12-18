import numpy as np, sys
from opt2 import N, I, J, h
def verts(x,y,t):
    c,s_=np.cos(t),np.sin(t)
    V=[]
    for a,b in ((.5,.5),(-.5,.5),(-.5,-.5),(.5,-.5)):
        V.append((x+a*c-b*s_, y+a*s_+b*c))
    return np.array(V)
def depth(A,B):
    best=np.inf
    for P in (A,B):
        for k in range(4):
            e=P[(k+1)%4]-P[k]; n=np.array([-e[1],e[0]]); n/=np.linalg.norm(n)
            pa=A@n; pb=B@n
            o=min(pa.max(),pb.max())-max(pa.min(),pb.min())
            best=min(best,o)
    return best
def check(z):
    x,y,t=z[:N],z[N:2*N],z[2*N:]
    Vs=[verts(x[i],y[i],t[i]) for i in range(N)]
    allv=np.vstack(Vs)
    mn=allv.min(); s=allv.max()
    md=max(depth(Vs[i],Vs[j]) for i,j in zip(I,J))
    return s, mn, md
def fix(z):
    # scale centers about origin slightly until separated, then shift to min 0
    z=z.copy()
    for eps in [0,1e-12,1e-11,1e-10,3e-10,1e-9,3e-9,1e-8,3e-8,1e-7,1e-6]:
        w=z.copy(); w[:2*N]*=(1+eps)
        x,y,t=w[:N],w[N:2*N],w[2*N:]
        Vs=np.vstack([verts(x[i],y[i],t[i]) for i in range(N)])
        w[:N]-=Vs[:,0].min()-1e-12; w[N:2*N]-=Vs[:,1].min()-1e-12
        s,mn,md=check(w)
        if md<=1e-13 and mn>=0: return w
    raise Exception('fail')
if __name__=='__main__':
    w=np.load(sys.argv[1]); z=w[:-1]
    z=fix(z); s,mn,md=check(z)
    print('s',repr(s),'min',mn,'maxdepth',md)
    with open(sys.argv[2],'w') as f:
        for i in range(N): f.write(f'{z[i]:.17g} {z[N+i]:.17g} {z[2*N+i]:.17g}\n')
