import json,numpy as np
p=json.load(open('work/post_0.1.json'))
lin={'P01': 0.0462, 'P02': 0.0316, 'P03': 0.0338, 'P04': 0.0198, 'P05': 0.0845, 'P06': 0.016, 'P07': 0.0131, 'P08': -0.0131, 'P09': 0.0094, 'P10': 0.0047, 'P11': 0.035, 'P12': -0.0005}
y={k:round(v[0],5) for k,v in p.items()}
sd={k:round(float(np.sqrt(v[0]**0*v[1]**2+(0.5*(v[0]-lin[k]))**2)),5) for k,v in p.items()}
nota="Cada estudio solo da 5 ecuaciones por brazo para 6 probabilidades de subgrupo (rango 5): queda una direccion no identificada. La cerre con la forma que comparten ambos estudios: logit p aditivo en edad y severidad dentro de cada brazo (efecto que varia por edad y severidad), ajustado conjuntamente a las tablas de ambos estudios (chi2 ~1 con 1 gl), con interaccion residual N(0,tau) via MCMC. Efecto = mezcla de cada poblacion sobre p1-p0. sd incluye ruido y discrepancia con modelo lineal."
json.dump({"y":y,"sd":sd,"nota":nota},open('resp1.json','w'),ensure_ascii=False)
print(y,sd,len(nota))
