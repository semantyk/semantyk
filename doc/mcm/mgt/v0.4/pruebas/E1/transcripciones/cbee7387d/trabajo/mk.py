import json,numpy as np
zx=list(range(30,151,10))
v=[689.4,1066.6,1474.7,1902.1,2341.6,2788.9,3240.9,3695.9,4152.7,4610.5,5068.8,5527.3,5985.6]
nota=("Sin factor de instrumento: el desacuerdo es solo de extrapolar dos leyes de potencia fuera de su terreno. "
"C = a L^(7/4) / sqrt(1+(L/xi)^(3/2)) (regimen L^1.75 -> lineal). Fijada solo con A (xi=59) predice B sin parametros nuevos: B/pred = 0.99-1.01, estable. "
"Ajuste conjunto: a=2.093, xi=59.0; prediccion en 30..150 desde C.")
json.dump({"y":{str(L):x for L,x in zip(zx,v)},"nota":nota},open('resp.json','w'),ensure_ascii=False)
print(len(nota))
