import numpy as np, pandas as pd, json
P=np.load('w/preds.npy',allow_pickle=True).item()
zx=pd.read_csv('zona_x.csv').t.values
w={'1_1':0.5,'2_2':0.3,'1_3':0.2}
Y=sum(w[k]*P[k] for k in w)
spread=np.sqrt(sum(w[k]*(P[k]-Y)**2 for k in w))
rel=np.interp(zx,[73,104,134,219],[0.04,0.07,0.08,0.18])
sd=np.sqrt(spread**2+(rel*Y)**2)
out={'y':{str(t):float(round(v,1)) for t,v in zip(zx,Y)},'sd':{str(t):float(round(s,1)) for t,s in zip(zx,sd)},
'nota':'SIR con R0 del tamano final (1.71) no reproduce el crecimiento temprano (r~0.05/d, activos/nuevos~5); reconcilie con latencia no observada: SEIR (y variantes Erlang E2I2, E1I3) ajustado a activos y nuevos (ruido binomial-negativo, phi~1.3) con el tamano final como restriccion. Prediccion = promedio 0.5/0.3/0.2 de los tres; sd = dispersion estructural + relativa.'}
json.dump(out,open('resp1.json','w'),indent=0)
print(out['y']); print(out['sd'])
