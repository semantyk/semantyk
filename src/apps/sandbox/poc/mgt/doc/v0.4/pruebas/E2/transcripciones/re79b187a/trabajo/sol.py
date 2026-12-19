import pandas as pd, numpy as np, json
c0,c1=-1.90774220e+03,-7.63510873e-05
Z=pd.read_csv('zona_x.csv')
y={i:round(float((a-c0)/(1+c1)),4) for i,a in zip(Z.id,Z.lectura_A)}
sd={i:0.01 for i in Z.id}
nota="Empareje eventos de B con el evento de A del mismo tipo mas cercano tras un desfase inicial por histograma; ajuste robusto lineal a-b=c0+c1*b (c0=-1907.7422 s, c1=-7.635e-5) con 3531 pares, residuo sd ~3 ms, sin salto en el hueco de B. hora=(lectura_A-c0)/(1+c1). sd=10 ms por posibles retrasos de A."
json.dump({"y":y,"sd":sd,"nota":nota},open('resp.json','w'),indent=1)
print(list(y.items())[:5])
