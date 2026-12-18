import numpy as np, pandas as pd, json, re
P=np.load('w/preds.npy',allow_pickle=True).item()
zx=pd.read_csv('zona_x.csv').t.values
for f in ['1_2','2_1','3_3']:
    P[f]=np.array(list(json.loads(open(f'w/out_{f}.txt').read().strip().split('\n')[-1]).values()))
ks=['1_1','2_2','1_3','1_2','2_1','3_3']; w={k:1/len(ks) for k in ks}; w['1_1']+=0.1; s=sum(w.values()); w={k:v/s for k,v in w.items()}
Y=sum(w[k]*P[k] for k in ks)
spread=np.sqrt(sum(w[k]*(P[k]-Y)**2 for k in ks))
rel=np.interp(zx,[73,104,134,219],[0.04,0.07,0.08,0.18])
sd=np.sqrt(spread**2+(rel*Y)**2)
out={'y':{str(t):float(round(v,1)) for t,v in zip(zx,Y)},'sd':{str(t):float(round(x,1)) for t,x in zip(zx,sd)},
'nota':'SIR con R0 del tamano final (1.71) no reproduce el crecimiento temprano (r~0.05/d, activos/nuevos~5): la latencia no observada (SEIR) reconcilia ambos extremos. Ajuste a activos y nuevos (ruido NB, phi~1.3) con tamano final como restriccion, para 6 variantes Erlang de E e I (indistinguibles en datos tempranos, pico 8.5k-9.7k). Prediccion = promedio de variantes; sd = dispersion estructural + relativa.'}
json.dump(out,open('resp2.json','w'),indent=0)
print({k:round(v) for k,v in out['y'].items()})
