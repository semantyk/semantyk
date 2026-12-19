import numpy as np, pandas as pd, json
from scipy.optimize import least_squares
A=pd.read_csv('../fuente_A.csv');B=pd.read_csv('../fuente_B.csv')
L=np.r_[A.L,B.L].astype(float); z=np.log(np.r_[A.y,B.y]); nA=len(A)
Lx=pd.read_csv('../zona_x.csv').L.values.astype(float)
w=np.r_[np.full(nA,0.0085),np.full(len(B),0.0043)]
def m2(p,m,L): la,al,lL0,be=p; return la+al*np.log(L)-(al-be)/m*np.log1p((L/np.exp(lL0))**m)
preds=[];ws=[]
for m in [1.5,2,2.5,3,4]:
    r=least_squares(lambda p:(m2(p,m,L)-z)/w,[0.9,1.7,4,1.0])
    preds.append(m2(r.x,m,Lx)); ws.append(np.exp(-r.cost))
ws=np.array(ws)/sum(ws); p=np.exp(np.average(preds,axis=0,weights=ws))
print(ws.round(3),p.round(1))
out={"y":{str(int(l)):round(float(v),1) for l,v in zip(Lx,p)},
 "nota":"Concluí que el desacuerdo no es un error de calibración sino un cambio de régimen: A sigue una ley de potencia y~L^1.70 y B una y~L^1.02, cada una internamente consistente con ~0.5 % de ruido. Las tomé en la misma escala y ajusté conjuntamente un modelo de cruce suave y=aL^α[1+(L/L0)^m]^(-(α-β)/m) (L0≈60, m≈2-3, α≈1.71, β≈1.01), promediando sobre m según su ajuste; la zona 30-150 cae en el cruce."}
json.dump(out,open('../resp.json','w'),ensure_ascii=False); print(len(out['nota']))
