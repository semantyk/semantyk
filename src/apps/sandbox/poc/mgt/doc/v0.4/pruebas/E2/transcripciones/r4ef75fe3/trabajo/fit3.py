import numpy as np,pandas as pd
from scipy.optimize import least_squares
L=pd.read_csv('lento.csv');R=pd.read_csv('rapido.csv');Z=pd.read_csv('zona_x.csv')
x=np.r_[L.x,R.x];y=np.r_[L.y,R.y];zx=Z.x.values
f=lambda t,x: t[0]*x+t[1]*x**2+t[2]*x**t[3]
s=least_squares(lambda t: np.log(f(t,x))-np.log(y),[0.18,0.34,0.24,1.7])
J=s.jac;cov=np.linalg.inv(J.T@J)*1e-4
print(s.x,np.sqrt(np.diag(cov)))
for m in [1.5,5/3,1.75]:
  g=lambda t,x: t[0]*x+t[1]*x**2+t[2]*x**m
  ss=least_squares(lambda t: np.log(g(t,x))-np.log(y),[0.18,0.34,0.24])
  print(m,ss.x,'chi2',np.sum((ss.fun/0.01)**2))
# Monte Carlo over param posterior
rng=np.random.default_rng(0)
T=rng.multivariate_normal(s.x,cov,4000)
P=np.array([f(t,zx) for t in T])
print(np.round(np.c_[zx,f(s.x,zx),P.std(0)/f(s.x,zx)*100],4))
# bootstrap by refitting on noisy resims
B=[]
for i in range(300):
  yy=f(s.x,x)*np.exp(rng.normal(0,0.01,len(x)))
  b=least_squares(lambda t: np.log(np.abs(f(t,x)))-np.log(yy),s.x)
  B.append(f(b.x,zx))
B=np.array(B);print('boot rel sd %',np.round(B.std(0)/f(s.x,zx)*100,2))
np.save('pB.npy',f(s.x,zx));np.save('sdB.npy',B.std(0))
