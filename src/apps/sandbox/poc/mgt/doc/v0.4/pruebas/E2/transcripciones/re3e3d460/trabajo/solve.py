import pandas as pd,numpy as np,json,sys
d=pd.read_csv(sys.argv[1]+'/estaciones.csv');r=pd.read_csv(sys.argv[1]+'/referencias.csv');z=pd.read_csv(sys.argv[1]+'/zona_x.csv')
x=d.dropna()
sA,sB,sR=0.05,0.15,0.03
rows=[];y=[];w=[]
for t,a,b in x[['dia','A','B']].values: rows.append([1,t,-1]);y.append(a-b);w.append(1/np.hypot(sA,sB))
m=d.merge(r,on='dia')
for t,a,b,v in m[['dia','A','B','valor_patron']].values:
    rows.append([1,t,0]);y.append(a-v);w.append(1/np.hypot(sA,sR))
    rows.append([0,0,1]);y.append(b-v);w.append(1/np.hypot(sB,sR))
X=np.array(rows,float);y=np.array(y);w=np.array(w)
Xw=X*w[:,None];yw=y*w
c,*_=np.linalg.lstsq(Xw,yw,rcond=None);cov=np.linalg.inv(Xw.T@Xw)
print('cA,bA,cB',c,np.sqrt(np.diag(cov)))
res=(y-X@c)*w;print('chi2/n',(res**2).mean())
dd=d.set_index('dia')
Y={};SD={}
for i,t in z[['id','dia']].values:
    g=np.array([1,t,0]);bias=g@c;vb=g@cov@g
    Y[i]=round(float(dd.A[t]-bias),4);SD[i]=round(float(np.sqrt(sA**2+vb+0.03**2)),4)
print(list(Y.items())[:5],list(SD.items())[:3],max(SD.values()))
# check refs
for t,v in r.values: print(t,v,dd.A[t]-(c[0]+c[1]*t))
json.dump({'y':Y,'sd':SD,'nota':'A-B deriva linealmente ~0.0034 C/dia (resid=ruido). Atribuyo la deriva a A: B sin tendencia anual, pendiente del error de A vs patron positiva (0.009+-0.004) y sin calentamiento de 1.2 C/ano. B: sesgo constante ~+0.72. A: sesgo ~+0.14+0.00336*dia. Ajuste conjunto por minimos cuadrados ponderados (D=A-B y patrones); s=A-sesgoA(dia).'},open(sys.argv[1]+'/resp.json','w'))
