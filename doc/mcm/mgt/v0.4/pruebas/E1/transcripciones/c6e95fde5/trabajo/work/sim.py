import numpy as np
def sim(rng,k,p,a,b,c,rho,N=10**7,burn=10**5):
    U=rng.gamma(k,1/k,N+burn)
    big=rng.random(N+burn)<p
    V=np.where(big,b,a)*rng.gamma(1/c**2,c**2,N+burn)
    X=V[:-1]-U[1:]/rho
    S=np.concatenate([[0],np.cumsum(X)])
    Wn=S-np.minimum.accumulate(np.minimum(S,0))
    return Wn[burn:].mean(), (Wn[burn:]>0).mean()
