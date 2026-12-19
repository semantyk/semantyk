import numpy as np, pandas as pd, json
exec(open('fit.py').read().split('res={}')[0])
d=np.load('res.npy',allow_pickle=True).item()
x,cov=d['cyl']
zt=z.t.values
f=lambda p: p[0]*surf('cyl',np.exp(p[1]),np.exp(p[2]),zt)[0]
y=f(x); J=np.zeros((14,3))
for i in range(3):
    h=np.zeros(3); h[i]=1e-5*max(1,abs(x[i])); J[:,i]=(f(x+h)-f(x-h))/(2*h[i])
sd=np.sqrt(np.einsum('ij,jk,ik->i',J,cov,J))
# residual check
r=(x[0]*surf('cyl',np.exp(x[1]),np.exp(x[2]),T)[0]-Y)/Y
print(np.round(r*1e3,2))
keys=open('zona_x.csv').read().split()[1:]
for k,a,b in zip(keys,y,sd): print(k,a,b,b/a)
sd2=np.sqrt(sd**2+(0.002*y)**2)
out={"y":{k:float(a) for k,a in zip(keys,y)},"sd":{k:float(b) for k,b in zip(keys,sd2)},
"nota":"Ajuste conjunto (corto+largo, error relativo 0.3%) de la solución exacta en serie de autofunciones para la temperatura superficial con convección (Bi, tau=R^2/alpha, theta0). Comparé placa, cilindro infinito y esfera (y barra/cubo): chi2 590/22.9/152 (n=28). Concluyo cilindro largo, Bi~3.85, R^2/alpha~1166, theta0~66.4. sd = propagación de covarianza de parámetros más 0.2% por modelo."}
json.dump(out,open('resp.json','w'),indent=1)
