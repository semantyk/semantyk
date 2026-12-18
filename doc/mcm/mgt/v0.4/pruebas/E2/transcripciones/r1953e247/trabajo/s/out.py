import json,numpy as np
d=json.load(open('s/avg.json'))
y={s:float(v) for s,v in zip(d['Zs'],d['y'])}
sd={s:float(v*np.sqrt(r**2+0.03**2)) for s,v,r in zip(d['Zs'],d['y'],d['rs'])}
nota=("Consenso a·x+b·x² rechazado: chi2=432 con 22 gl, residuos sistemáticos de ±8%. Cada régimen por separado pide una corrección ~x^1.7 (lento: m=1.75±0.19; rápido: 1.69±0.10; x¹ excluida en rápido). Modelo y=a x+b x²+c x^m ajustado conjuntamente en log: a=0.184, b=0.339, c=0.245, m=1.71, chi2=20.9/20. Promedié sobre m por verosimilitud; formas de cruce alternativas que ajustan coinciden a ~1%. sd = paramétrica ⊕ 3% estructural. En la zona media el consenso subestima ~20%.")
json.dump({'y':y,'sd':sd,'nota':nota},open('respuesta.json','w'),ensure_ascii=False,indent=1)
print(len(nota))
