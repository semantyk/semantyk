import pandas as pd,numpy as np,json
from scipy.optimize import least_squares
L=pd.read_csv('lento.csv');R=pd.read_csv('rapido.csv')
x=np.r_[L.x,R.x];y=np.r_[L.y,R.y]
Zs=list(pd.read_csv('zona_x.csv',dtype=str).x);xz=np.array([float(s) for s in Zs])
ms=np.linspace(1.3,1.98,69);chis=[];preds=[];sds=[]
for m in ms:
  f=lambda p,x:p[0]*x+p[1]*x**2+p[2]*x**m
  r=least_squares(lambda p: np.log(np.abs(f(p,x)))-np.log(y),[0.18,0.35,0.3])
  chis.append(np.sum((r.fun/.01)**2))
  J=r.jac;cov=np.linalg.inv(J.T@J)*0.01**2
  # pred jacobian in log
  yp=f(r.x,xz);G=np.c_[xz,xz**2,xz**m]/yp[:,None]
  sds.append(np.sqrt(np.einsum('ij,jk,ik->i',G,cov,G)))
  preds.append(yp)
chis=np.array(chis);preds=np.array(preds);sds=np.array(sds)
w=np.exp(-(chis-chis.min())/2);w/=w.sum()
i=chis.argmin();print('best m',ms[i],chis[i])
for m,c in zip(ms[::4],chis[::4]):print(round(m,3),round(c,1))
lp=np.log(preds);mu=(w[:,None]*lp).sum(0)
var=(w[:,None]*((lp-mu)**2+sds**2)).sum(0)
ym=np.exp(mu);rs=np.sqrt(var)
for s,a,b,c in zip(Zs,ym,rs,preds[i]):print(s,round(a,5),round(b*100,2),'%',round(c,5))
json.dump({'Zs':Zs,'y':list(ym),'rs':list(rs)},open('s/avg.json','w'))
