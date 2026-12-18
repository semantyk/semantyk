import numpy as np, json
a=np.load('post_0.4.npy'); b=np.load('post_0.25.npy')
m=(a[0]+b[0])/2; sd=np.maximum(a[1],0.005)
keys=[f'P{i:02d}' for i in range(1,13)]
out={'y':{k:round(float(v),5) for k,v in zip(keys,m)},'sd':{k:round(float(v),5) for k,v in zip(keys,sd)},
 'nota':'Por brazo, las probabilidades de los 6 subgrupos se infieren de las 5 restricciones (est.1 por edad, est.2 por severidad, con sus diseños como pesos). Al faltar 1 g.l. por brazo, uso un modelo logit edad+severidad con interacción con prior normal (sd 0.25-0.4), MCMC con verosimilitud binomial; el efecto por población es la media ponderada de p1-p0 por subgrupo. La contradicción cruda se explica por la distinta asignación del tratamiento entre subgrupos (Simpson).'}
json.dump(out,open('respuesta.json','w'),indent=1); print(json.dumps(out))
