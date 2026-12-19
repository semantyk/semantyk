import numpy as np
def wait_mean(rho, U, V, burn=0.05):
    # U,V arrays same length; X_n = V_n - U_{n+1}/rho
    X = V[:-1] - U[1:]/rho
    S = np.concatenate([[0.0], np.cumsum(X)])
    W = S - np.minimum.accumulate(S)
    b = int(len(W)*burn)
    return W[b:].mean()
