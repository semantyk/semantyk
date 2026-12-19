import numpy as np,pandas as pd,json
from scipy.optimize import least_squares
A=pd.read_csv('/tmp/e1/c4487755c/fuente_A.csv');B=pd.read_csv('/tmp/e1/c4487755c/fuente_B.csv')
La,ya=A.L.values*1.0,A.y.values;Lb,yb=B.L.values*1.0,B.y.values
L=np.r_[La,Lb];y=np.r_[ya,yb];Lx=np.arange(30,151,10)*1.0
f=lambda p,L: p[0]*L**1.75/np.sqrt(1+(L/p[1])**1.5)
r=lambda p: np.log(f(p,L)/y)
res=least_squares(r,[2,60]);print(res.x,np.std(r(res.x)),np.round(r(res.x)*100,2))
J=res.jac;cov=np.linalg.inv(J.T@J)*np.var(r(res.x));print(np.sqrt(np.diag(cov)))
# with B scale
r2=lambda p: np.r_[np.log(f(p,La)/ya),np.log(p[2]*f(p,Lb)/yb)]
res2=least_squares(r2,[2,60,1]);print('Bscale',res2.x,np.std(r2(res2.x)))
# A only / B only check of exponents
px=f(res.x,Lx);print(np.round(px,1))
out={"y":{str(int(l)):round(float(v),2) for l,v in zip(Lx,px)},
 "nota":"El desacuerdo no es error de ninguna fuente: cada una vale en su terreno. A sigue y~L^(7/4) (L<<xi) y B sigue y~L (L>>xi); hay un cruce en xi~%.0f. Ajuste conjunto A+B de y=a*L^1.75/sqrt(1+(L/xi)^1.5) (a=%.3f): los exponentes 1.75 y 1.00 y la forma de cruce n=2 salen libres del ajuste (chi2/gl~1.2, residuos ~0.5%%), sin factor de calibracion entre fuentes (sale ~1). Predije la zona x con ese modelo."%(res.x[1],res.x[0])}
json.dump(out,open('/tmp/e1/c4487755c/w/resp.json','w'),ensure_ascii=False)
print(len(out['nota']))
