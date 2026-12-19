import numpy as np, pandas as pd
from scipy.optimize import least_squares
lo=pd.read_csv('regimen_bajo.csv'); hi=pd.read_csv('regimen_alto.csv'); zx=pd.read_csv('zona_x.csv').x.values
d=pd.concat([lo,hi]); x=d.x.values; y=d.y.values; z=d.z.values
def H(p,x):
    s=1j*x; tz,zz,tp,zp=p[1:5]
    return np.exp(p[0])*(1+2*zz*s*np.exp(tz)+(s*np.exp(tz))**2)/(1+2*zp*s*np.exp(tp)+(s*np.exp(tp))**2)
def res(p):
    h=H(p,x); return np.r_[(np.log(abs(h))-np.log(y))/0.01,(np.angle(h)-z)/(0.01*abs(z))]
r=least_squares(res,[-0.508,-3.331,0.2522,-3.6752,2.9852],x_scale='jac')
p=r.x; J=r.jac; C=np.linalg.inv(J.T@J)
print('chi2',2*r.cost,p,np.sqrt(np.diag(C)))
rr=res(p); n=len(x)
for nm,sl in [('lny lo',slice(0,40)),('lny hi',slice(40,80)),('z lo',slice(80,120)),('z hi',slice(120,160))]:
    print(nm, round(np.sum(rr[sl]**2),1), round(rr[sl].mean(),2))
# prediction uncertainty
f=lambda q: np.log(abs(H(q,zx)))
J2=np.array([(f(p+e)-f(p-e))/2e-6 for e in np.eye(5)*1e-6]).T
sd=np.sqrt(np.einsum('ij,jk,ik->i',J2,C,J2))
print(np.round(np.exp(f(p)),4)); print(np.round(sd,3))
# implied parameters
tz,zz,tp,zp=np.exp(p[1]),p[2],np.exp(p[3]),p[4]
print('K',np.exp(p[0]),'wz',1/tz,'zz',zz,'wp',1/tp,'zp',zp,'Hinf',np.exp(p[0])*tz**2/tp**2)
r1=tp*(zp+np.sqrt(zp**2-1)); r2=tp*(zp-np.sqrt(zp**2-1)); print('pole corners',1/r1,1/r2)
