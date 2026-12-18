import numpy as np, pandas as pd, json
from scipy.optimize import least_squares
A=pd.read_csv('/tmp/e2/r44eea9fe/instrumento_A.csv'); B=pd.read_csv('/tmp/e2/r44eea9fe/instrumento_B.csv')
Z=pd.read_csv('/tmp/e2/r44eea9fe/zona_x.csv')
xa,ra=A.x.values,A.lectura.values; xb,rb=B.x.values,B.lectura.values; xz=Z.x.values
forms={'quad':(lambda y,k: y*(1+k[0]*y),[0.005]),'cubic':(lambda y,k: y*(1+k[0]*y+k[1]*y**2),[0.005,0]),
 'exp':(lambda y,k: y*np.exp(k[0]*y),[0.005]),'hyp':(lambda y,k: y/(1-k[0]*y),[0.005]),
 'pow':(lambda y,k: y*(1+k[0]*y**k[1]),[0.005,1.0])}
sA=0.0129
preds=[];sds=[]
for name,(fn,k0) in forms.items():
    def res(p):
        a,c,al,b=p[:4]; k=p[4:]
        return np.r_[(ra-(a*xa**b+c))/sA,(rb-fn(al*xb**b,k))/(0.003*rb)]
    s=least_squares(res,[3.4,0.8,3.5,0.62]+k0)
    cov=np.linalg.pinv(s.jac.T@s.jac)*max(1,np.sum(s.fun**2)/(len(s.fun)-len(s.x)))
    al,b=s.x[2],s.x[3]; yz=al*xz**b
    G=np.c_[xz**b, al*xz**b*np.log(xz)]; C=cov[2:4,2:4]
    sd=np.sqrt(np.einsum('ij,jk,ik->i',G,C,G))
    preds.append(yz);sds.append(sd)
P=np.array(preds);S=np.array(sds)
m=P.mean(0); sd=np.sqrt((S**2).mean(0)+P.var(0))
for i,x in enumerate(xz): print(Z.id[i],x,round(m[i],4),round(sd[i],4),round(sd[i]/m[i]*100,2),'%')
out={"y":{Z.id[i]:float(m[i]) for i in range(12)},"sd":{Z.id[i]:float(sd[i]) for i in range(12)},
"nota":"A: lectura=g*y+c, ajuste a*x^b+c da beta=0.621 (sin info de alpha). B: ajuste potencia solo da beta aparente 0.686, luego B es expansivo a y grande. Ajuste conjunto con beta compartido y B=f(y), f'(0)=1, varias formas suaves (y(1+ky), exp, y/(1-ky), cubica, potencia); alpha~4.20-4.27. Promedio de modelos; sd = estadistica + dispersion entre modelos."}
json.dump(out,open('/tmp/e2/r44eea9fe/resp.json','w'),indent=1)
