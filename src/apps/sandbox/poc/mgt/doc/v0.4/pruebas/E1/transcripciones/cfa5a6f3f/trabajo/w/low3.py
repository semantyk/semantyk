from low2 import *
for k in (18,20,22,25):
  U=st.gamma(k,scale=1/k)
  for vk in ('norm','gamma'):
    for c in (0.05,0.06,0.07):
      V=Vmix(vk,c=c)
      r=[stats_low(rho,U,V) for rho in (0.11,0.15)]
      print(k,vk,c,' '.join(f"N*pw={N*a:.3g} y={b:.3g}" for a,b in r))
