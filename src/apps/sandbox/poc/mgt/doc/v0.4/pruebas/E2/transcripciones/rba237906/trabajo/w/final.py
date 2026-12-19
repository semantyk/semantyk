import numpy as np, pandas as pd, json
exec(open('w/eff.py').read().split('fits={}')[0])
fits=np.load('w/fits.npy',allow_pickle=True).item(); bsd=np.load('w/bootsd.npy')
wts={'logit':.4,'probit':.2,'cloglog':.15,'lin':.15,'log':.1}
Ps=sorted(W); y={};sd={}
for i,P in enumerate(Ps):
    e={n:W[P]@(fits[(n,1)][0]-fits[(n,0)][0]) for n in wts}
    m=sum(wts[n]*e[n] for n in wts); spread=np.sqrt(sum(wts[n]*(e[n]-m)**2 for n in wts))
    y[P]=round(float(m),5); sd[P]=round(float(np.sqrt(bsd[i]**2+spread**2+0.006**2)),5)
nota=("Por brazo, el diseño por celda + resultados por edad (E1) y por severidad (E2) dan 5 ecuaciones para 6 probabilidades: falta 1 grado de libertad (interacción edad×severidad). Supuse sin interacción y ajusté por MLE modelos aditivos (logit, probit, cloglog, lineal, log) por brazo; todos ajustan igual. Promedio ponderado centrado en logit; sd = bootstrap + dispersión entre modelos + margen por interacción. Efecto = suma de proporciones × (p1−p0) por celda.")
json.dump({'y':y,'sd':sd,'nota':nota},open('respuesta.json','w'),ensure_ascii=False,indent=1)
print(y);print(sd);print(len(nota))
