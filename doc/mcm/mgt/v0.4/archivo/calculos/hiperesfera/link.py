import numpy as np
def stereo(P):  # S^3 -> R^3 from pole (0,0,0,1)... use generic pole
    pole=np.array([0.3,0.5,-0.4,0.7]); pole/=np.linalg.norm(pole)
    # rotate so pole -> e4
    Q,_=np.linalg.qr(np.column_stack([pole,np.eye(4)[:,:3]]))
    Q=np.column_stack([Q[:,1:],Q[:,0]])
    Y=P@Q
    if np.dot(Q[:,3],pole)<0: Y[:,3]*=-1
    return Y[:,:3]/(1-Y[:,3:4])
def gauss_link(A,B):
    A=stereo(A);B=stereo(B)
    dA=np.roll(A,-1,0)-A; dB=np.roll(B,-1,0)-B
    mA=A+dA/2; mB=B+dB/2
    tot=0
    for i in range(len(mA)):
        r=mA[i]-mB; n=np.linalg.norm(r,axis=1)**3
        tot+=np.sum(np.einsum('j,kj->k',dA[i],np.cross(dB,r))/n)
    return tot/(4*np.pi)
def toC(P): return P[:,0]+1j*P[:,1], P[:,2]+1j*P[:,3]
def fromC(u,v): return np.column_stack([u.real,u.imag,v.real,v.imag])
