from low2 import *
s=0.06
for p in (0.18,0.2):
  a=1/(np.exp(s*s/2)*((1-p)+p*np.e))
  V=[(1-p,st.lognorm(s,scale=a)),(p,st.lognorm(s,scale=a*np.e))]
  for k in (19,20,21,22,23):
    U=st.gamma(k,scale=1/k)
    r=[stats_low(rho,U,V) for rho in (0.05,0.08,0.11,0.15)]
    print(p,k,' '.join(f"N*pw={N*a_:.3g} y={b:.3g}" for a_,b in r))
