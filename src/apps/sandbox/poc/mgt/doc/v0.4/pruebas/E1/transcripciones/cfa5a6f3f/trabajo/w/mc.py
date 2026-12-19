import numpy as np
def ymc(rho, su, sv, N=10_000_000, reps=1, seed=0):
    rng=np.random.default_rng(seed)
    out=[]
    for r in range(reps):
        X = sv(rng,N) - su(rng,N)/rho
        S = np.cumsum(X)
        m = np.minimum.accumulate(np.minimum(S,0))
        W = S - m
        out.append(W[N//20:].mean())
    return np.mean(out), np.std(out)/np.sqrt(reps) if reps>1 else 0
def gam_u(s):
    k=1/s**2
    return lambda rng,N: rng.gamma(k,1/k,N)
def mix_v(p=0.2,m1=0.75,m2=2.0,c=0.06,kind='gamma'):
    def f(rng,N):
        hi = rng.random(N)<p
        base = np.where(hi,m2,m1)
        if kind=='gamma':
            k=1/c**2; g=rng.gamma(k,1/k,N)
        else:
            g=rng.normal(1,c,N)
        return base*g
    return f
def emp(x, scale=True):
    x=np.asarray(x); 
    if scale: x=x/x.mean()
    return lambda rng,N: rng.choice(x,N)
