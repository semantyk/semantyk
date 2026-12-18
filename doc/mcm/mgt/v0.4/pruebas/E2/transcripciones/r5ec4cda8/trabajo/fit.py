import numpy as np, pandas as pd
from scipy.optimize import least_squares
b=pd.read_csv('bajo.csv'); a=pd.read_csv('alto.csv'); z=pd.read_csv('zona_x.csv',dtype=str)
x=np.r_[b.x,a.x]; y=np.r_[b.y,a.y]
lx,ly=np.log(x),np.log(y)
print("slopes low",np.diff(np.log(b.y))/np.diff(np.log(b.x)))
print("slopes high",np.diff(np.log(a.y))/np.diff(np.log(a.x)))
zx=z.x.astype(float).values
models={
 'haldane':(lambda p,x: p[0]*x/(p[1]+x+x**2/p[2]),[30,1,0.5]),
 'haldane_n':(lambda p,x: p[0]*x/(p[1]+x+(x/p[2])**p[3]),[30,1,1,2]),
 'hill_inh':(lambda p,x: p[0]*x**p[3]/(p[1]+x**p[3]+x**(p[3]+1)/p[2]),[30,1,0.5,1]),
 'genA':(lambda p,x: p[0]*x**p[1]/(1+(x/p[2])**p[3]),[20,1,0.3,2.5]),
 'genB':(lambda p,x: p[0]*x/((1+x/p[1])*(1+(x/p[2])**p[3])),[20,0.3,1,1.5]),
 'aiba':(lambda p,x: p[0]*x/(p[1]+x)*np.exp(-x/p[2]),[30,1,3]),
}
for n,(f,p0) in models.items():
  r=least_squares(lambda p: np.log(np.abs(f(p,x)))-ly, p0, max_nfev=20000)
  res=r.fun; k=len(p0); ssr=(res**2).sum()
  aic=len(x)*np.log(ssr/len(x))+2*k
  print(n, np.round(r.x,4), 'rms',np.sqrt(ssr/len(x)).round(4),'aic',aic.round(1))
  print('  low res',np.round(res[:12]*100,1)); print('  hi res',np.round(res[12:]*100,1))
  print('  pred',np.round(f(r.x,zx),3))
