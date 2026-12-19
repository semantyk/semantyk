import numpy as np, sys
sys.argv=['x']
exec(open('post.py').read().split('Hobs=')[0].split('def nll_low')[0])
th0=np.array([21.0,0.1805,0.7639,0.045,0.1252])
steps=[0.5,0.005,0.005,0.005,0.01]
res=[]
for i in range(-1,5):
  th=th0.copy()
  if i>=0: th[i]+=steps[i]
  a=low(th,0.15); b=low(th,0.11)
  res.append(np.log([a[0],a[1],a[2],b[0]]))
res=np.array(res); L0=res[0]; LJ=((res[1:]-L0)/np.array(steps)[:,None]).T
np.save('L0.npy',L0); np.save('LJ.npy',LJ); print(np.exp(L0)); print(LJ)
