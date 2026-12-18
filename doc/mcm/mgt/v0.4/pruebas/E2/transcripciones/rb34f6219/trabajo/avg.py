import numpy as np, pandas as pd, json
from scipy.optimize import least_squares
A=pd.read_csv('instrumento_A.csv'); B=pd.read_csv('instrumento_B.csv'); Z=pd.read_csv('zona_x.csv')
xa,ya=A.x.values,A.lectura.values; xb,yb=B.x.values,B.lectura.values; xz=Z.x.values
out=[]
for m in np.linspace(0.6,2.2,33):
    def res(p):
        a,c,b,al,k=p; y=al*xb**b
        return np.r_[(a*xa**b+c-ya)/0.0129,(y*(1+k*y**m)-yb)/(0.003*yb)]
    r=least_squares(res,[3.37,0.84,0.62,4.2,0.008/9**(m-1)],x_scale='jac')
    p=r.x; chi=np.sum(r.fun**2)
    J=r.jac; cov=np.linalg.pinv(J.T@J)
    yz=p[3]*xz**p[2]
    G=np.c_[np.zeros((12,2)), p[3]*xz**p[2]*np.log(xz), xz**p[2], np.zeros(12)]
    sd=np.sqrt(np.einsum('ij,jk,ik->i',G,cov,G))
    out.append((m,chi,yz,sd,p))
chis=np.array([o[1] for o in out]); w=np.exp(-(chis-chis.min())/2); w/=w.sum()
Y=np.array([o[2] for o in out]); S=np.array([o[3] for o in out])
mu=w@Y; var=w@(S**2+(Y-mu)**2); sd=np.sqrt(var)
for o,wi in zip(out,w): print('%.2f chi %.2f w %.3f alpha %.4f beta %.4f'%(o[0],o[1],wi,o[4][3],o[4][2]))
print(np.round(mu,4)); print(np.round(sd,4)); print(np.round(sd/mu,4))
ans={'y':{i:float(v) for i,v in zip(Z.id,mu)},'sd':{i:float(s) for i,s in zip(Z.id,sd)},
 'nota':"A: lineal con ganancia y cero libres -> da beta (=0.621) pero no alfa. B: f(y)=y(1+k y^m), f'(0)=1, convexa (lee de mas, ~8-14%); fija alfa por extrapolacion a y->0. Ajuste conjunto con beta compartida, ruidos 0.3%; promedio bayesiano sobre m (perfil chi2, m~1.2), alfa~4.27. y=alfa x^beta; sd incluye dispersion por forma de f."}
json.dump(ans,open('resp.json','w'),indent=1)
