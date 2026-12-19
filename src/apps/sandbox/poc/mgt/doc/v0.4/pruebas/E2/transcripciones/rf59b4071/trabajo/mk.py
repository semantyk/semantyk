import json,pandas as pd
d=json.load(open('avgm.json')); ids=pd.read_csv('zona_x.csv').id.tolist()
out={'y':{i:round(v,5) for i,v in zip(ids,d['m'])},'sd':{i:round(v,5) for i,v in zip(ids,d['sd'])},
'nota':"Modelo y=alpha*x^beta. A (lineal, ganancia/cero libres) fija la forma: beta≈0.62 (sin sesgo por ser lineal), pero no alpha. B (f(0)=0, f'(0)=1, expansivo: su beta aparente 0.686 está sesgado) fija la escala alpha≈4.2–4.3 al anclar su pendiente en el origen. Ajuste conjunto con beta compartida y f=y(1+k y^m); promedié sobre m por verosimilitud (m≈1–1.5) y sobre formas alternativas; sd incluye incertidumbre de parámetros y de forma de f."}
json.dump(out,open('resp1.json','w'),ensure_ascii=False,indent=1)
