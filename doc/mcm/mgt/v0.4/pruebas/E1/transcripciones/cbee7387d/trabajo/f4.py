import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
LA,yA=A.L.values.astype(float),A.y.values;LB,yB=B.L.values.astype(float),B.y.values
lb=np.log(LB);X=np.vstack([lb**2,lb,np.ones_like(lb)]).T
c,res,_,_=np.linalg.lstsq(X,np.log(yB),rcond=None)
cov=np.linalg.inv(X.T@X)*0.005**2
print('B quad',c,np.sqrt(np.diag(cov)))
la=np.log(LA);X=np.vstack([la**2,la,np.ones_like(la)]).T
c,res,_,_=np.linalg.lstsq(X,np.log(yA),rcond=None);cov=np.linalg.inv(X.T@X)*0.005**2
print('A quad',c,np.sqrt(np.diag(cov)))
def model(L,la,al,lxi,p): return np.exp(la+al*np.log(L)-(al-1)/p*np.log1p(np.exp(p*(np.log(L)-lxi))))
def res(th,p,kfree):
    la_,al,lxi=th[:3]; lk=th[3] if kfree else 0
    rA=np.log(model(LA,la_,al,lxi,p))-np.log(yA)
    rB=np.log(model(LB,la_,al,lxi,p))+lk-np.log(yB)
    return np.concatenate([rA,rB])/0.005
for kfree in [False,True]:
  print('kfree',kfree)
  for p in [0.5,1,1.5,2,3,4,6,10,20]:
    best=None
    for lxi0 in np.log([10,20,40,60,100,200,400]):
        th0=[0.78,1.715,lxi0]+([0.0] if kfree else [])
        r=least_squares(res,th0,args=(p,kfree))
        if best is None or r.cost<best.cost: best=r
    th=best.x
    zx=np.arange(30,151,10.)
    pred=model(zx,*th[:3],p)
    print(f'p={p} chi2={2*best.cost:.1f} al={th[1]:.4f} xi={np.exp(th[2]):.1f}',('k=%.3f'%np.exp(th[3]) if kfree else ''),np.round(pred[[0,4,8,12]],1))
