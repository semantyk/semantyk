import numpy as np,json
o=np.load('w/out.npy',allow_pickle=True).item()
w={'F2c':0.3,'F2corrA':0.25,'F2':0.25,'F4deriv':0.12,'kink':0.08}
yv=sum(w[k]*o[k] for k in w)/sum(w.values())
Z=range(30,151,10)
nota=("El desacuerdo no es error de ninguna fuente sino un cruce de regimen: A sigue y~L^1.74 (L pequeno) y B y~L (L grande, pendiente ~49). "
"Ambas se recuperan con una forma de cruce y=aL^p(1+(L/c)^q)^(-(p-1)/q) (p~1.74, c~58, q~1.5) ajustada a A y B juntas; "
"prediccion = promedio de variantes de cruce ponderado por ajuste. El cruce cae en L~30-60, justo en la zona x.")
json.dump({'y':{str(L):round(float(v),2) for L,v in zip(Z,yv)},'nota':nota},open('w/resp.json','w'),ensure_ascii=False)
print(len(nota),{L:round(float(v),1) for L,v in zip(Z,yv)})
