import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('instrumento_A.csv'); B=pd.read_csv('instrumento_B.csv')
xa,ra=A.x.values,A.lectura.values; xb,rb=B.x.values,B.lectura.values
sA=0.0129; 
forms={
 'quad':(lambda y,k: y*(1+k[0]*y),[0.01]),
 'cubic':(lambda y,k: y*(1+k[0]*y+k[1]*y**2),[0.01,0]),
 'exp':(lambda y,k: y*np.exp(k[0]*y),[0.01]),
 'inv':(lambda y,k: y/(1-k[0]*y),[0.01]),
 'pow':(lambda y,k: y+k[0]*y**k[1],[0.01,2.0]),
 'tanh_inv':(lambda y,k: np.arctanh(np.clip(k[0]*y,0,0.999))/k[0],[0.02]),
 'sinh':(lambda y,k: np.sinh(k[0]*y)/k[0],[0.02]),
}
zx=pd.read_csv('zona_x.csv').x.values
out={}
for n,(fn,k0) in forms.items():
    nk=len(k0)
    def res(p):
        c,b,be,al=p[:4];k=p[4:]
        rA=(ra-(c+b*xa**be))/sA
        yb=al*xb**be
        rB=(rb-fn(yb,k))/(0.003*rb)
        return np.concatenate([rA,rB])
    p0=[0.8,3.4,0.62,4.0]+k0
    r=least_squares(res,p0,x_scale='jac')
    J=r.jac; cov=np.linalg.pinv(J.T@J)*1  # chi2 units already
    chi=np.sum(r.fun**2); 
    rA=r.fun[:30];rB=r.fun[30:]
    p=r.x; se=np.sqrt(np.diag(cov))
    print(f"{n:9s} beta={p[2]:.4f}±{se[2]:.4f} alpha={p[3]:.4f}±{se[3]:.4f} k={p[4:]} chiA={np.sum(rA**2):.1f} chiB={np.sum(rB**2):.1f}")
    out[n]=(p[3],p[2])
    print('   pred', np.round(p[3]*zx**p[2],4))
