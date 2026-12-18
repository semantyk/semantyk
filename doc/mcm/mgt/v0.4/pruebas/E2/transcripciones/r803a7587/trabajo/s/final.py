import numpy as np,pandas as pd,pickle,json
res=pickle.load(open('s/res2.pkl','rb'))
z=pd.read_csv('zona_x.csv',dtype=str);keys=list(z.x)
w={'mm_inhn_m':0.3,'mm2_inh':0.2,'mm_inh_pow':0.2,'mm_inhn':0.1,'hill_inhn':0.1,'rat_2_2sum':0.1}
L=np.array([np.log(res[k][2]) for k in w]);W=np.array(list(w.values()))
m=(W[:,None]*L).sum(0);v=(W[:,None]*(L-m)**2).sum(0)
yp=np.exp(m);sd=yp*np.sqrt(v+0.015**2)
print(np.round(yp,3));print(np.round(sd/yp,3))
json.dump({'y':{k:float(a) for k,a in zip(keys,yp)},'sd':{k:float(s) for k,s in zip(keys,sd)},
 'nota':'Haldane clasico descartado (pendiente alta log-log ~-1.6, no -1). Ajuste en log de varias formas MM x inhibicion con exponente libre (1/(1+(x/Ki)^n)^m, (1+x/Ki)^n), doble saturacion, Hill, suma de dos procesos. Ensamble ponderado por validacion cruzada quitando los puntos internos de cada regimen; media geometrica. sd = dispersion entre modelos combinada con 1.5%.'},
 open('resp.json','w'),ensure_ascii=False)
