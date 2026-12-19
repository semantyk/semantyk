import numpy as np, sys
from scipy.optimize import minimize
from check import polys, check
loc=np.array([[1,1],[-1,1],[-1,-1],[1,-1]])*0.5
def V(p):
    x,y,t=p[0::3],p[1::3],p[2::3]; c,s=np.cos(t),np.sin(t)
    return x[:,None]+loc[:,0]*c[:,None]-loc[:,1]*s[:,None], y[:,None]+loc[:,0]*s[:,None]+loc[:,1]*c[:,None]
def polish(A,thr=1.9,iters=300,margin=0.0):
    N=len(A); P=polys(A)
    pairs=[]; init=[]
    for i in range(N):
        for j in range(i+1,N):
            if np.hypot(*(A[i,:2]-A[j,:2]))<thr:
                best=(-9,None)
                for R in (P[i],P[j]):
                    for k in range(2):
                        e=R[k+1]-R[k]; n=np.array([-e[1],e[0]]); n/=np.linalg.norm(n)
                        for sg in (1,-1):
                            a=P[i]@(sg*n); b=P[j]@(sg*n)
                            g=b.min()-a.max()
                            if g>best[0]: best=(g,(np.arctan2(sg*n[1],sg*n[0]),(b.min()+a.max())/2))
                pairs.append((i,j)); init.append(best[1])
    pairs=np.array(pairs); I,J=pairs[:,0],pairs[:,1]; M=len(pairs)
    V0x,V0y=V(A.reshape(-1))
    S0=max(V0x.max(),V0y.max())
    z0=np.concatenate([A.reshape(-1),np.array(init).reshape(-1),[S0]])
    n3=3*N
    def cons(z):
        p=z[:n3]; ph=z[n3:n3+2*M:2]; cc=z[n3+1:n3+2*M:2]; S=z[-1]
        vx,vy=V(p); nx,ny=np.cos(ph),np.sin(ph)
        ci=cc[:,None]-(vx[I]*nx[:,None]+vy[I]*ny[:,None])-margin
        cj=(vx[J]*nx[:,None]+vy[J]*ny[:,None])-cc[:,None]-margin
        return np.concatenate([ci.ravel(),cj.ravel(),vx.ravel(),vy.ravel(),(S-vx).ravel(),(S-vy).ravel()])
    r=minimize(lambda z:z[-1],z0,jac=lambda z:np.eye(len(z))[-1],constraints=[{'type':'ineq','fun':cons}],method='SLSQP',options={'maxiter':iters,'ftol':1e-15})
    return r.x[:n3].reshape(-1,3),r.x[-1],r
if __name__=='__main__':
    A=np.loadtxt(sys.argv[1])
    B,S,r=polish(A)
    print(r.message,S,check(B))
    np.savetxt(sys.argv[2],B,fmt='%.16f')
