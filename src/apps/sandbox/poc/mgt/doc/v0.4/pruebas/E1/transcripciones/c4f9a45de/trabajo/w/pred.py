import json,numpy as np
from fit import *
d=json.load(open('fit2.json'))
phi=np.array(d['phi']); phi0=np.array(d['phi0']); r0=np.array(d['r0']); J=np.array(d['J'])
def tot(ph):
    rr=r0+J@(ph-phi0); return nll_samples(ph)+0.5*(((rr-obs)/sig)**2).sum()
# numeric hessian
e=np.array([0.01,0.02,0.002,0.05,0.05]); H=np.zeros((5,5))
for i in range(5):
  for j in range(5):
    di=np.zeros(5);di[i]=e[i];dj=np.zeros(5);dj[j]=e[j]
    H[i,j]=(tot(phi+di+dj)-tot(phi+di-dj)-tot(phi-di+dj)+tot(phi-di-dj))/(4*e[i]*e[j])
C=np.linalg.inv(H)
print('sd phi',np.sqrt(np.diag(C)))
m0=mid_vec(phi)
Jm=np.zeros((11,5))
for i in range(5):
    dd=np.zeros(5); dd[i]=np.sqrt(C[i,i])
    Jm[:,i]=(mid_vec(phi+dd)-mid_vec(phi-dd))/(2*dd[i])
sd=np.sqrt(np.einsum('ij,jk,ik->i',Jm,C,Jm))
yy=np.exp(m0)-0.001
for r,a,s in zip(zx,yy,sd): print(r,f'{a:.6g}',f'sd_log={s:.4f}')
np.save('C.npy',C); np.save('pred_map.npy',yy)
pd.DataFrame({'rho':zx,'y':yy}).to_csv('../resp1.csv',index=False)
