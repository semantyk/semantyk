import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('/tmp/e2/r44eea9fe/instrumento_A.csv'); B=pd.read_csv('/tmp/e2/r44eea9fe/instrumento_B.csv')
Z=pd.read_csv('/tmp/e2/r44eea9fe/zona_x.csv')
xa,ra=A.x.values,A.lectura.values; xb,rb=B.x.values,B.lectura.values
forms={
 'quad':(lambda y,k: y*(1+k[0]*y),1),
 'cubic':(lambda y,k: y*(1+k[0]*y+k[1]*y**2),2),
 'exp':(lambda y,k: y*np.exp(k[0]*y),1),
 'hyp':(lambda y,k: y/(1-k[0]*y),1),
 'sq':(lambda y,k: y*(1+k[0]*y**2),1),
 'pow':(lambda y,k: y*(1+k[0]*y**k[1]) ,2),
}
sA=0.0129; 
for name,(fn,nk) in forms.items():
    def res(p):
        a,c,al,b=p[:4]; k=p[4:]
        r1=(ra-(a*xa**b+c))/sA
        r2=(rb-fn(al*xb**b,k))/(0.003*rb)
        return np.r_[r1,r2]
    p0=[3.4,0.8,3.5,0.62]+([0.005]*nk if name!='pow' else [0.005,1.0])
    s=least_squares(res,p0)
    J=s.jac; cov=np.linalg.pinv(J.T@J); chi=np.sum(s.fun**2)/(len(s.fun)-len(p0))
    al,b=s.x[2],s.x[3]
    yz=al*Z.x.values**b
    print(name,'chi2/dof %.2f'%chi,'alpha %.4f±%.4f beta %.4f±%.4f'%(al,np.sqrt(cov[2,2]),b,np.sqrt(cov[3,3])),'k',s.x[4:])
    print('   yz',np.round(yz,4))
