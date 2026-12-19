import numpy as np, pandas as pd, json
from scipy.optimize import least_squares
A=pd.read_csv('instrumento_A.csv');B=pd.read_csv('instrumento_B.csv');Z=pd.read_csv('zona_x.csv')
xa,ra=A.x.values,A.lectura.values; xb,rb=B.x.values,B.lectura.values; xz=Z.x.values
def res(p,m):
    G,c,al,be,k=p
    return np.r_[(G*al*xa**be+c-ra)/0.013,(al*xb**be*(1+k*(al*xb**be)**m)-rb)/(0.003*rb)]
ms=np.linspace(0.5,2.5,41); chis=[];Ys=[];Ss=[]
p=[0.9,0.83,3.7,0.62,0.07]
for m in ms:
  s=least_squares(res,p,args=(m,),x_scale='jac'); p=s.x
  J=s.jac; cov=np.linalg.pinv(J.T@J)
  Y=p[2]*xz**p[3]
  g=np.c_[np.zeros((12,2)), xz**p[3], p[2]*xz**p[3]*np.log(xz), np.zeros(12)]
  sd=np.sqrt(np.einsum('ij,jk,ik->i',g,cov,g))
  chis.append(np.sum(s.fun**2)); Ys.append(Y); Ss.append(sd)
chis=np.array(chis); w=np.exp(-(chis-chis.min())/2); w/=w.sum()
Ys=np.array(Ys); Ss=np.array(Ss)
for m,c,wi,y in zip(ms,chis,w,Ys): 
  if wi>0.005: print(round(m,2),round(c,2),round(wi,3),np.round(y[[0,5,6,11]],3))
mean=(w[:,None]*Ys).sum(0); var=(w[:,None]*(Ss**2+(Ys-mean)**2)).sum(0)
print('mean',np.round(mean,4)); print('sd%',np.round(100*np.sqrt(var)/mean,2))
json.dump({'m':mean.tolist(),'sd':np.sqrt(var).tolist()},open('avgm.json','w'))
