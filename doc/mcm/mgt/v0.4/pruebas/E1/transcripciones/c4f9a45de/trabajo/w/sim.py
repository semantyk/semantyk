import numpy as np
def lindley_mean(X, w0=0.0, chunk=2_000_000):
    tot=0.0; w=w0; n=0
    for i in range(0,len(X),chunk):
        x=X[i:i+chunk]
        S=np.cumsum(x)+w
        m=np.minimum.accumulate(np.minimum(S,0))  # min(0, min_k S_k) with start w>=0
        W=S-m
        tot+=W.sum(); n+=len(x); w=W[-1]
    return tot/n, w
def gen(rng,N,kU,p,a,b,kV,rho):
    U=rng.gamma(kU,1/kU,N)
    hi=rng.random(N)>p
    V=rng.gamma(kV,1/kV,N)*np.where(hi,b,a)
    return V-U/rho
