import numpy as np, itertools
d=np.load('d.npz');t=d['t']
sl=slice(15,-15)
def feats(x,v,deg=3):
    F=[];names=[]
    for i in range(deg+1):
        for j in range(deg+1-i):
            F.append(x**i*v**j);names.append(f'x{i}v{j}')
    return np.array(F).T,names
for deg in [2,3,4]:
  best=None
  for x0 in np.linspace(-1.5,0.5,401):
    X=np.concatenate([d['xs'][sl],(x0+d['X2'])[sl]]);V=np.concatenate([d['v1'][sl],d['vs'][sl]]);A=np.concatenate([d['a1'][sl],d['a2'][sl]])
    F,n=feats(X,V,deg);c,res,*_=np.linalg.lstsq(F,A,rcond=None)
    r=np.sum((F@c-A)**2)
    if best is None or r<best[0]: best=(r,x0,c,n)
  print(deg,best[0],best[1]);print(dict(zip(best[3],best[2].round(3))))
