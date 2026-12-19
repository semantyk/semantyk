import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('instrumento_A.csv');B=pd.read_csv('instrumento_B.csv');Z=pd.read_csv('zona_x.csv')
xa,la=A.x.values,A.lectura.values; xb,lb=B.x.values,B.lectura.values; xz=Z.x.values
sa=0.003*3.4  # approx 0.3% y(1) in A units ~ 3.4*... use rms
hs={
 'quad':(lambda u,g: u*(1+g[0]*u),1),
 'cubic':(lambda u,g: u*(1+g[0]*u+g[1]*u*u),2),
 'exp':(lambda u,g: u*np.exp(g[0]*u),1),
 'pole':(lambda u,g: u/(1-g[0]*u),1),
 'pow':(lambda u,g: u*(1+g[0]*u**g[1]),2),
}
for name,(h,ng) in hs.items():
  def res(p):
    c,k,al,be=p[:4]; g=p[4:]
    ra=(c+k*xa**be-la)/0.013
    u=al*xb**be; rb=(h(u,g)-lb)/(0.003*lb)
    return np.r_[ra,rb]
  p0=[0.8,3.4,3.,0.62]+[0.01]*ng
  if name=='pow': p0[-1]=1.0
  s=least_squares(res,p0)
  J=s.jac; chi=np.sum(s.fun**2); dof=len(s.fun)-len(p0)
  cov=np.linalg.pinv(J.T@J)*max(1,chi/dof)
  al,be=s.x[2],s.x[3]
  yz=al*xz**be
  # propagate
  G=np.zeros((len(xz),len(s.x))); G[:,2]=xz**be; G[:,3]=al*xz**be*np.log(xz)
  sd=np.sqrt(np.einsum('ij,jk,ik->i',G,cov,G))
  print(name,'chi2/dof %.2f'%(chi/dof),'al %.4f be %.4f'%(al,be),'g',s.x[4:],'sd al %.4f'%np.sqrt(cov[2,2]))
  print('  y',np.round(yz,4)); print('  sd',np.round(sd,4))
