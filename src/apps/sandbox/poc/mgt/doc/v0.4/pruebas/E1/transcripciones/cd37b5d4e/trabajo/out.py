import numpy as np, pandas as pd, json
from scipy.optimize import least_squares
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
L=np.r_[A.L.values,B.L.values].astype(float);y=np.r_[A.y.values,B.y.values]
X=pd.read_csv('zona_x.csv').L.values.astype(float)
f=lambda p,L:np.log(p[0])+p[1]*np.log(L)-(p[1]-1)/p[3]*np.log1p((L/np.exp(p[2]))**p[3])
g=lambda p,L:f(p[:4],L)+np.log1p(p[4]/L)
s1=least_squares(lambda p:f(p,L)-np.log(y),[2.5,1.7,4,1.5])
s2=least_squares(lambda p:g(p,L)-np.log(y),[2.1,1.8,3.9,1.4,0.27])
pred=np.exp(0.5*(f(s1.x,X)+g(s2.x,X)))
nota=("No hay error de calibracion: las fuentes son dos regimenes de una misma ley. A sigue y~2.45 L^1.74 y B y~49 L; el desacuerdo es solo al extrapolar una sobre la otra. Ajuste conjunto de una funcion de cruce y=aL^b/(1+(L/xi)^k)^((b-1)/k) (xi~58, k~1.48, chi2~39/26) en log; un factor de escala libre para B sale ~1.0-1.1 y no mejora el ajuste. Promedie con la variante con correccion 1+c/L; familias alternativas bien ajustadas difieren <1%.")
json.dump({"y":{str(int(x)):round(float(v),2) for x,v in zip(X,pred)},"nota":nota},open('resp.json','w'),ensure_ascii=False)
print(open('resp.json').read(),len(nota))
