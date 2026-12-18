import numpy as np
def meanwait(A,V,burn=0.05):
    # A interarrival times after each customer (A[k] between k and k+1), V service
    X=V[:-1]-A[:-1]
    S=np.concatenate([[0.0],np.cumsum(X)])
    m=np.minimum.accumulate(np.minimum(S,0))
    W=S-m
    b=int(len(W)*burn)
    return W[b:].mean(), (W[b:]>0).mean()
