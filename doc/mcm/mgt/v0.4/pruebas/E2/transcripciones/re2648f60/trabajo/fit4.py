import numpy as np, pandas as pd, json
from scipy.optimize import least_squares
L=pd.read_csv('lento.csv');R=pd.read_csv('rapido.csv');Z=pd.read_csv('zona_x.csv',dtype=str)
x=np.r_[L.x,R.x];y=np.r_[L.y,R.y]; zx=Z.x.astype(float).values
models={
 'sum':(lambda p,x: np.exp(p[0])*x+np.exp(p[1])*x**2,[np.log(.18),np.log(.37)]),
 'three':(lambda p,x: np.exp(p[0])*x+np.exp(p[2])*x**p[3]+np.exp(p[1])*x**2,[np.log(.18),np.log(.33),np.log(.3),1.7]),
 'three15':(lambda p,x: np.exp(p[0])*x+np.exp(p[2])*x**1.5+np.exp(p[1])*x**2,[np.log(.18),np.log(.33),np.log(.3)]),
 'gen':(lambda p,x: np.exp(p[0])*x*(1+(x/np.exp(p[1]))**p[2])**(1/p[2]),[np.log(.19),np.log(.5),1.0]),
}
out={}
for k,(m,p0) in models.items():
    r=least_squares(lambda p: (np.log(m(p,x))-np.log(y))/0.01,p0)
    J=r.jac; cov=np.linalg.inv(J.T@J)
    chi2=np.sum(r.fun**2); dof=len(x)-len(p0)
    # propagate
    eps=1e-6; pr=m(r.x,zx)
    G=np.array([(np.log(m(r.x+eps*np.eye(len(p0))[i],zx))-np.log(pr))/eps for i in range(len(p0))]).T
    sdl=np.sqrt(np.einsum('ij,jk,ik->i',G,cov,G))
    print(k,np.round(r.x,4),np.round(np.sqrt(np.diag(cov)),4),'chi2',round(chi2,1),dof)
    print('  pred',np.round(pr,4)); print('  relsd',np.round(sdl,3))
    out[k]=(pr,sdl)
np.save('preds.npy',{k:(v[0],v[1]) for k,v in out.items()},allow_pickle=True)
s=out['sum'][0]; t=out['three'][0]; print('three/sum',np.round(t/s,3))
