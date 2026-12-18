import numpy as np, pandas as pd, json
from scipy.optimize import least_squares
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
La,ya=A.L.values*1.0,A.y.values;Lb,yb=B.L.values*1.0,B.y.values
Lx=np.arange(30,151,10)*1.0
def g(c,d,b,s,L): return ((c*L**d)**(-s)+(b*L)**(-s))**(-1/s)
L=np.r_[La,Lb];y=np.r_[ya,yb]
res=lambda q:(g(*q,L)-y)/y/0.005
r=least_squares(res,[2.45,1.74,49,2]);C=np.linalg.inv(r.jac.T@r.jac)*max(1,np.sum(r.fun**2)/(len(y)-4))
rng=np.random.default_rng(0);S=rng.multivariate_normal(r.x,C,4000)
P=np.array([g(*s,Lx) for s in S]);m=g(*r.x,Lx)
print(r.x);print(np.round(m,1));print('rel sd %',np.round(P.std(0)/m*100,2))
for dfix in (1.75,):
  r2=least_squares(lambda q:(g(q[0],dfix,q[1],2,L)-y)/y/0.005,[2.4,49]);print('d=1.75',r2.x,np.sum(r2.fun**2),np.round(g(r2.x[0],dfix,r2.x[1],2,Lx),1))
r3=least_squares(lambda q:(g(*q,2,L)-y)/y/0.005,[2.45,1.74,49]);m3=g(*r3.x,2,Lx);print('s=2',r3.x,np.sum(r3.fun**2))
nota=("El desacuerdo no es un error de calibración: es un cambio de régimen. A (L pequeño) sigue y≈cL^d con d≈1.74; B (L grande) es casi lineal, y≈bL. Un ajuste conjunto con la forma de cruce 1/y²=1/(cL^d)²+1/(bL)² (c≈2.45, d≈1.74, b≈49.1, cruce L≈60) describe ambas fuentes a ~0.5 % sin factor de escala; dejando libre un factor para B sale 0.96±0.05, compatible con 1, y el exponente de la forma libre sale 2.0. Predije con ese modelo conjunto.")
print(len(nota))
json.dump({"y":{str(int(l)):round(float(v),2) for l,v in zip(Lx,m3)},"nota":nota},open('w/resp.json','w'),ensure_ascii=False)
print(open('w/resp.json').read())
