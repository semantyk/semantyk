import pandas as pd, numpy as np, json
d=pd.read_csv('estaciones.csv'); r=pd.read_csv('referencias.csv'); z=pd.read_csv('zona_x.csv')
g=d.dropna().copy(); t=g.dia.values; D=(g.B-g.A).values
X=np.c_[np.ones(len(t)),t]; b,_,_,_=np.linalg.lstsq(X,D,rcond=None); e=D-X@b
cov=np.linalg.inv(X.T@X)*e.var(ddof=2); c0,c1=b; a1=-c1
m=d.merge(r,on='dia')
a0_A=(m.A-m.valor_patron-a1*m.dia).values; seA=np.sqrt(.05**2+.03**2)/np.sqrt(5)
a0_B=(m.B-m.valor_patron).values - c0; seB=np.sqrt(.15**2+.03**2+cov[0,0]*5)/np.sqrt(5)
wA,wB=1/seA**2,1/seB**2; a0=(a0_A.mean()*wA+a0_B.mean()*wB)/(wA+wB); se0=(wA+wB)**-.5
print('a1',a1,'c0',c0,'a0A',a0_A.mean(),'a0B',a0_B.mean(),'a0',a0,se0, 'resA',a0_A-a0_A.mean())
A=d.set_index('dia').A
y={};sd={}
for i,dd in zip(z.id,z.dia):
    y[i]=round(float(A[dd]-a0-a1*dd),3)
    sd[i]=round(float(np.sqrt(.05**2+se0**2+cov[1,1]*dd**2+0.03**2)),3)
nota=("A: ruido ~0.05 pero deriva lineal +0.0034 C/dia (B-A cae linealmente; A muestra tendencia de +1.3 C/ano y B ninguna, y el error de A frente al patron crece). "
      "B: sesgo constante ~+0.72 C, ruido 0.15, sin deriva. Calibre: pendiente de la deriva desde B-A en todos los dias comunes; "
      "offset desde los 5 dias patron (A y B combinados por varianza). y = A - a0 - a1*dia.")
json.dump({'y':y,'sd':sd,'nota':nota},open('resp.json','w'),indent=1)
print(list(y.items())[:5], list(sd.values())[:3], list(sd.values())[-3:])
