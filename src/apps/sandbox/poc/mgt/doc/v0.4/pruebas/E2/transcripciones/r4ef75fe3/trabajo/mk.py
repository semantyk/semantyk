import numpy as np,pandas as pd,json
Z=pd.read_csv('zona_x.csv',dtype=str); keys=list(Z.x)
zx=Z.x.astype(float).values
pB=np.load('pB.npy');sdB=np.load('sdB.npy')
a,b,c,m=0.18433199,0.33919151,0.24488277,1.7106919
pD=0.1844*zx*(1+(zx/0.3593)**0.7999)**(0.9562/0.7999)
pA=0.1912*zx+0.4187*zx**2
print(np.round((pA/pB-1)*100,1))
sd=np.sqrt(sdB**2+(pB-pD)**2+(0.01*pB)**2)
nota=("Consenso a·x+b·x² rechazado: chi2=432 con 24 datos al 1%, residuos sistemáticos de ±8%. Las correcciones medidas en cada régimen no son la otra ley: lento y/x=a+d·x^0.76, rápido y/x²=b+c·x^-0.31. Una sola pieza intermedia c·x^m las explica a ambas (q=m-1, p=m-2). Modelo: y=a·x+b·x²+c·x^m, a=0.1843, b=0.3392, c=0.2449, m=1.711; chi2=21 (dof 20). sd = bootstrap ⊕ diferencia con una mezcla alternativa ⊕ 1%. El consenso subestima la zona intermedia ~8-21%.")
print(len(nota))
json.dump({"y":{k:float(v) for k,v in zip(keys,pB)},"sd":{k:float(v) for k,v in zip(keys,sd)},"nota":nota},open('respuesta.json','w'),ensure_ascii=False,indent=1)
