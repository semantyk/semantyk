import numpy as np, pandas as pd, pickle, json
out=pickle.load(open('out.pkl','rb'))
z=pd.read_csv('zona_x.csv',dtype=str); keys=list(z.x)
use=['genhal','hillinh','mm_inh2','genhal_h','sbpl','mm_inh_sq']
a=np.array([out[n][0]+2*out[n][1]+2*out[n][1]*(out[n][1]+1)/(24-out[n][1]-1) for n in use])
w=np.exp(-(a-a.min())/2); w/=w.sum(); print(dict(zip(use,np.round(w,3))))
P=np.log(np.array([out[n][2] for n in use])); S=np.array([out[n][3] for n in use])
m=(w[:,None]*P).sum(0); v=(w[:,None]*((P-m)**2+S**2)).sum(0)
y=np.exp(m); sdl=np.sqrt(v+0.02**2)
print(np.round(y,3)); print(np.round(sdl,3))
res={"y":{k:float(yy) for k,yy in zip(keys,y)},"sd":{k:float(yy*s) for k,yy,s in zip(keys,y,sdl)},
"nota":"Ajuste ponderado en log (error 1.5%) de 6 familias tipo activacion saturante x inhibicion a alta x (MM/Hill x (1+(x/Ki)^n), Haldane generalizado, potencia rota suave); Haldane clasico descartado (pendiente alta ~ -1.6). Prediccion = promedio por pesos AICc en log; sd = dispersion entre modelos + incertidumbre parametrica + 2% de margen."}
json.dump(res,open('resp.json','w'),indent=1)
