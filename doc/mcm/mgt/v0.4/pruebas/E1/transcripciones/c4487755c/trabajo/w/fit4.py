import numpy as np,pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('/tmp/e1/c4487755c/fuente_A.csv');B=pd.read_csv('/tmp/e1/c4487755c/fuente_B.csv')
La,ya=A.L.values*1.0,A.y.values;Lb,yb=B.L.values*1.0,B.y.values
L=np.r_[La,Lb];y=np.r_[ya,yb]
Lx=np.arange(30,151,10)*1.0
def f(p,L,m):
  la,pp,q,lx=p
  return np.exp(la)*L**pp*(1+(L/np.exp(lx))**m)**(-(pp-q)/m)
best=None
for m in [0.5,0.75,1,1.25,1.5,1.75,2,2.5,3,4,6]:
  r=lambda p: np.log(f(p,L,m)/y)/0.005
  sols=[]
  for lx0 in [3,3.5,4,4.5,5]:
    try:
      res=least_squares(r,[0.8,1.7,1.0,lx0]); sols.append(res)
    except: pass
  res=min(sols,key=lambda s:s.cost)
  c2=2*res.cost
  print('m=%.2f chi2=%.2f'%(m,c2),np.round(res.x,4),'xi=%.1f'%np.exp(res.x[3]),np.round(f(res.x,Lx,m)[[0,3,6,9,12]],0))
# m free
r=lambda p: np.log(f(p[:4],L,p[4])/y)/0.005
res=least_squares(r,[0.8,1.7,1.0,4,1.5],bounds=([-5,1,0.5,1,0.1],[5,3,1.5,8,20]))
print('free',np.round(res.x,4),2*res.cost)
J=res.jac; cov=np.linalg.inv(J.T@J); print('sd',np.round(np.sqrt(np.diag(cov)),4))
px=f(res.x[:4],Lx,res.x[4]); print(np.round(px,1))
# propagate
g=[];eps=1e-6
for i in range(5):
  d=np.zeros(5);d[i]=eps; g.append((np.log(f((res.x+d)[:4],Lx,(res.x+d)[4]))-np.log(px))/eps)
G=np.array(g).T; print('rel sd pred',np.round(np.sqrt(np.einsum('ij,jk,ik->i',G,cov,G)),3))
