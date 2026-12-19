import numpy as np, pandas as pd, json
from scipy.optimize import least_squares
A=pd.read_csv('instrumento_A.csv'); B=pd.read_csv('instrumento_B.csv')
xa,ra=A.x.values,A.lectura.values; xb,rb=B.x.values,B.lectura.values
Z=pd.read_csv('zona_x.csv'); zx=Z.x.values; ids=Z.id.values
sA=0.0129
forms={
 'quad':(lambda y,k: y*(1+k[0]*y),[0.01]),
 'cubic':(lambda y,k: y*(1+k[0]*y+k[1]*y**2),[0.01,0]),
 'exp':(lambda y,k: y*np.exp(k[0]*y),[0.01]),
 'inv':(lambda y,k: y/(1-k[0]*y),[0.01]),
 'pow':(lambda y,k: y+k[0]*y**k[1],[0.01,2.0]),
}
rng=np.random.default_rng(0); samples=[]; means=[]
for n,(fn,k0) in forms.items():
    def res(p):
        c,b,be,al=p[:4];k=p[4:]
        return np.concatenate([(ra-(c+b*xa**be))/sA,(rb-fn(al*xb**be,k))/(0.003*rb)])
    r=least_squares(res,[0.8,3.4,0.62,4.0]+k0,x_scale='jac')
    cov=np.linalg.pinv(r.jac.T@r.jac)
    P=rng.multivariate_normal(r.x,cov,4000)
    pr=P[:,3:4]*zx[None,:]**P[:,2:3]
    samples.append(pr); means.append(r.x[3]*zx**r.x[2])
    print(n, np.round(pr.std(0)/pr.mean(0)*100,2))
S=np.vstack(samples); m=S.mean(0); sd=S.std(0)
print(np.round(m,4)); print(np.round(sd/m*100,2))
json.dump({'m':list(m),'sd':list(sd)},open('res.json','w'))
