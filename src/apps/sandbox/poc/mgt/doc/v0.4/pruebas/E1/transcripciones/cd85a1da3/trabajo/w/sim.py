import numpy as np, scipy.stats as st, sys
rng=np.random.default_rng(int(sys.argv[2]))
k=21.18; p=0.1805; m1=0.7639; s1=0.045; s2=0.1252; m2=(1-(1-p)*m1)/p
def V(n):
  b=rng.random(n)<p
  k1=(m1/s1)**2; k2=(m2/s2)**2
  return np.where(b, rng.gamma(k2,m2/k2,n), rng.gamma(k1,m1/k1,n))
rho=float(sys.argv[1]); N=10**7; reps=int(sys.argv[3])
out=[]
w0=0.0
for r in range(reps):
  X=V(N)-rng.gamma(k,1/k,N)/rho
  S=np.cumsum(X)+w0
  W=S-np.minimum(np.minimum.accumulate(S),0)
  # W_n is wait of customer n+1; fine
  out.append(W.mean()); w0=W[-1]
out=np.array(out[1:])
print(rho,out.mean(),out.std(ddof=1),out.std(ddof=1)/out.mean())
