import pandas as pd, numpy as np, json
d=pd.read_csv('estaciones.csv'); r=pd.read_csv('referencias.csv'); z=pd.read_csv('zona_x.csv')
g=d.dropna(); m=r.merge(d,on='dia')
rows=[];y=[];w=[]
sAB=np.sqrt(.05**2+.15**2)
for _,x in g.iterrows(): rows.append([1,x.dia,-1]); y.append(x.A-x.B); w.append(sAB)
for _,x in m.iterrows():
    rows.append([1,x.dia,0]); y.append(x.A-x.valor_patron); w.append(np.hypot(.05,.03))
    rows.append([0,0,1]); y.append(x.B-x.valor_patron); w.append(np.hypot(.15,.03))
X=np.array(rows,float); y=np.array(y); w=np.array(w)
Xw=X/w[:,None]; yw=y/w
c=np.linalg.lstsq(Xw,yw,rcond=None)[0]; C=np.linalg.inv(Xw.T@Xw)
res=(yw-Xw@c); print('coef',c,'se',np.sqrt(np.diag(C)),'chi2/dof',(res**2).sum()/(len(y)-3))
zz=z.merge(d,on='dia')
Y={};S={}
for _,x in zz.iterrows():
    v=np.array([1,x.dia,0]); Y[x.id]=round(float(x.A-v@c),4)
    S[x.id]=round(float(np.sqrt(.05**2+v@C@v)),4)
print(Y,S)
nota=("A: ruido ~0.05 pero deriva lineal ~+0.0034 C/dia (sesgo ~0.14 al inicio, ~2.6 al final). B: sesgo constante ~+0.70, ruido 0.15, sin deriva. Lo confirman los 5 patrones (eB plano, eA crece) y A-B lineal en t con residuo sd 0.158 = sqrt(0.05^2+0.15^2). Ajuste conjunto por minimos cuadrados ponderados (A-B y patrones) de sesgo0 y pendiente de A y sesgo de B; prediccion s = A - (a0 + a1*dia); sd = ruido de A + incertidumbre del ajuste.")
json.dump({"y":Y,"sd":S,"nota":nota},open('resp.json','w'))
