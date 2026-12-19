import numpy as np, pandas as pd, json
from scipy.optimize import least_squares
A=pd.read_csv('instrumento_A.csv');B=pd.read_csv('instrumento_B.csv');Z=pd.read_csv('zona_x.csv')
xa,ra=A.x.values,A.lectura.values; xb,rb=B.x.values,B.lectura.values; xz=Z.x.values
sA=0.013
forms={'quad':(lambda y,k: y*(1+k[0]*y),1),'cubic':(lambda y,k: y*(1+k[0]*y+k[1]*y*y),2),
 'sat':(lambda y,k: y/(1+k[0]*y),1),'exp':(lambda y,k: np.expm1(k[0]*y)/k[0],1)}
preds={};sds={}
rng=np.random.default_rng(0)
for name,(f,nk) in forms.items():
  def mk(ra_,rb_):
    def res(p):
      G,c,al,be=p[:4]; k=p[4:]
      return np.r_[(G*al*xa**be+c-ra_)/sA,(f(al*xb**be,k)-rb_)/(0.003*rb)]
    return res
  p0=[0.8,0.84,4.2,0.62]+([0.006] if name!='sat' else [-0.006])+([0.0] if nk==2 else [])
  s=least_squares(mk(ra,rb),p0,x_scale='jac'); p=s.x
  fitA=p[0]*p[2]*xa**p[3]+p[1]; fitB=f(p[2]*xb**p[3],p[4:])
  rA=ra-fitA; rB=rb-fitB
  Y=[]
  for i in range(200):
    raa=fitA+rng.choice(rA,30); rbb=fitB+rng.choice(rB,36)
    q=least_squares(mk(raa,rbb),p,x_scale='jac').x
    Y.append(q[2]*xz**q[3])
  Y=np.array(Y); preds[name]=p[2]*xz**p[3]; sds[name]=Y.std(0)
  print(name,np.round(preds[name],4)); print('  sd%',np.round(100*sds[name]/preds[name],2))
P=np.array(list(preds.values())); S=np.array(list(sds.values()))
m=P.mean(0); sd=np.sqrt((S**2).mean(0)+P.var(0))
print('avg',np.round(m,4)); print('sd%',np.round(100*sd/m,2))
json.dump({'m':m.tolist(),'sd':sd.tolist()},open('avg.json','w'))
