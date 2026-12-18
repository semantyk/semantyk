import numpy as np, pandas as pd
def lindley_mean(X, burn=0):
    # W_n = S_n - min(0, min_k S_k), chunked
    tot=0.0; cnt=0; w=0.0
    for i in range(0,len(X),2_000_000):
        x=X[i:i+2_000_000]
        S=np.cumsum(x)+w
        m=np.minimum.accumulate(np.minimum(S,0))
        W=S-m
        # W_n uses w_prev: W_n = max(0,W_{n-1}+x_n) ; with S including w as offset, min with 0 handles reset
        tot+=W.sum(); cnt+=len(W); w=W[-1]
    return tot/cnt
def ysim(rho, genU, genV, n=10**7, seed=0, reps=1):
    r=[]
    for k in range(reps):
        rng=np.random.default_rng(seed+k)
        U=genU(rng,n+1); V=genV(rng,n+1)
        # wait of customer n: W_n = max(0, W_{n-1} + V_{n-1} - A_n)
        X=V[:-1]-U[1:]/rho
        r.append(lindley_mean(X))
    return np.mean(r), np.std(r)/np.sqrt(reps) if reps>1 else 0
