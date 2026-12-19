import numpy as np, pandas as pd, json
Z=pd.read_csv('zona_x.csv',dtype=str)
P=np.load('preds.npy',allow_pickle=True).item()
pr,sl=P['three']; sd=pr*np.sqrt(sl**2+0.02**2)
ans={"y":{k:float(v) for k,v in zip(Z.x,pr)},"sd":{k:float(v) for k,v in zip(Z.x,sd)},
"nota":"La suma a·x+b·x² es inconsistente con los datos (chi2=432/22): en lento la pendiente local sube como x^0.75 y en rápido y/x² baja como x^-0.3, no como x^1 ni x^-1. Ambas correcciones apuntan a un tercer término c·x^m con m≈1.7 que domina la zona intermedia. Ajusté y=a x + c x^m + b x² a los 24 puntos en log (chi2=20.9/20; a=0.184, b=0.339, c=0.245, m=1.71±0.03). Predice 9-26% por encima del consenso. sd: propagación de covarianza + 2% de error de modelo."}
assert len(ans['nota'])<=600, len(ans['nota'])
json.dump(ans,open('respuesta.json','w'),ensure_ascii=False,indent=1)
print(len(ans['nota']))
