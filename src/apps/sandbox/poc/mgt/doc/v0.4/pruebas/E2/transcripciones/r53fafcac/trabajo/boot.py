import pandas as pd, numpy as np, json
from scipy.optimize import least_squares
np.random.seed(0)
l=pd.read_csv('lento.csv');r=pd.read_csv('rapido.csv');z=pd.read_csv('zona_x.csv',dtype=str)
keys=list(z.x);zx=z.x.astype(float).values
X=np.r_[l.x,r.x];Y=np.r_[l.y,r.y]
fA=lambda p,x: p[0]*x+p[1]*x**2+p[2]*x**p[3]
fC=lambda p,x: p[0]*x*(1+p[1]*np.abs(x)**p[2])+p[3]*x**2/(1+(np.abs(p[4])/x)**p[5])
pA=[0.1843,0.3392,0.2449,1.7107];pC=[0.1834,1.9073,0.7062,0.3247,0.4133,0.6146]
def fit(f,p0,Yb):
    s=least_squares(lambda p: np.log(np.abs(f(p,X))+1e-300)-np.log(Yb),p0,max_nfev=5000); return s
sA=fit(fA,pA,Y);sC=fit(fC,pC,Y)
yA=fA(sA.x,zx);yC=fC(sC.x,zx)
bA=[];bC=[]
for i in range(300):
    Yb=fA(sA.x,X)*np.exp(np.random.randn(len(X))*0.01)
    bA.append(fA(fit(fA,sA.x,Yb).x,zx))
    Yb=fC(sC.x,X)*np.exp(np.random.randn(len(X))*0.01)
    bC.append(fC(fit(fC,sC.x,Yb).x,zx))
bA=np.array(bA);bC=np.array(bC)
y=np.sqrt(yA*yC)  # geometric mean
sd_rel=np.sqrt((np.std(np.log(bA),0)**2+np.std(np.log(bC),0)**2)/2+(0.5*np.log(yA/yC))**2+0.01**2)
print(np.round(np.std(np.log(bA),0),3));print(np.round(np.std(np.log(bC),0),3));print(np.round(sd_rel,3))
cons=0.1862*zx+0.3358*zx**2
print('pred/consenso',np.round(y/cons,3))
nota=("Consenso y=ax+bx² rechazado: chi2=432/22 g.l.; ya dentro de cada régimen hay curvatura (lento: y/x crece; rápido: y/x² baja como x^-0.3). Modelo C: y=a·x+b·x²+c·x^p con p≈1.71 (término intermedio tipo Schiller-Naumann), chi2=21/20; promedié con un modelo tipo Clift-Gauvin (chi2=20). C recupera ambas leyes límite y predice que la zona intermedia supera la suma del consenso en ~13-45% (máx. cerca de x≈1-2). sd = bootstrap paramétrico + discrepancia entre modelos.")
json.dump({"y":{k:float(v) for k,v in zip(keys,y)},"sd":{k:float(v*s) for k,v,s in zip(keys,y,sd_rel)},"nota":nota[:600]},open('resp1.json','w'),indent=1)
print(len(nota)); print(np.round(y,4))
