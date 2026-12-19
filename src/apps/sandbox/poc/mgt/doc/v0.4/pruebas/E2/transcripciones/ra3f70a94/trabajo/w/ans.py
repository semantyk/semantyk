import numpy as np,pandas as pd,json
zx=pd.read_csv('/tmp/e2/ra3f70a94/zona_x.csv').t.values
P={(1,1):[1226,1781,2437,3411,4627,5839,7255,8469,9155,9337,8853,7849,6733,5396,4159,3230,2368,1707,1269,896],
(1,2):[1218,1763,2402,3345,4506,5645,6943,8012,8563,8616,8059,7052,5985,4745,3623,2794,2034,1458,1079,759],
(1,3):[1215,1757,2391,3321,4461,5570,6820,7827,8325,8330,7755,6763,5730,4542,3472,2683,1961,1411,1049,741],
(2,1):[1242,1809,2481,3488,4756,6035,7546,8859,9607,9800,9253,8129,6894,5438,4116,3144,2261,1598,1168,810]}
nl={(1,1):569.02,(1,2):568.73,(1,3):568.75,(2,1):571.81}
m=min(nl.values()); w=np.array([np.exp(-(nl[k]-m)) for k in P]); w/=w.sum()
A=np.array([P[k] for k in P],float)
mu=(w[:,None]*A).sum(0); vm=(w[:,None]*(A-mu)**2).sum(0)
Y=np.load('/tmp/e2/ra3f70a94/w/Y.npy'); vp=Y.var(0)
sd=np.sqrt(vm+vp+(0.02*mu)**2)
print(np.round(w,3)); print(np.round(mu).astype(int)); print(np.round(sd).astype(int))
ans={"y":{str(t):float(round(v,1)) for t,v in zip(zx,mu)},"sd":{str(t):float(round(s,1)) for t,s in zip(zx,sd)},
"nota":"Choque: SIR con r~0.05/d y activos/nuevos~5.2 da R0~1.35, pero el tamaño final (z=0.696) exige R0=-ln(1-z)/z=1.71 (válido para cualquier distribución de etapas). Reconcilié con una fase latente no activa (SEIR): R0=(1+rD)(1+rL). Ajusté por verosimilitud binomial negativa los 72 días con R0 fijado por el tamaño final; L~5-8 d, D~6-7 d. Promedié formas Erlang de I (k=1,2,3) por verosimilitud; sd = paramétrica (Hessiano) + entre modelos + 2%."}
json.dump(ans,open('/tmp/e2/ra3f70a94/respuesta.json','w'),ensure_ascii=False)
print(len(ans['nota']))
