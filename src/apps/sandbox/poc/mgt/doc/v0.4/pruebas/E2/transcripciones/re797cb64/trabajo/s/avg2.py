import pandas as pd,numpy as np,json
out=np.load('/tmp/e2/re797cb64/s/out.npy',allow_pickle=True).item()
b=pd.read_csv('/tmp/e2/re797cb64/bajo.csv');a=pd.read_csv('/tmp/e2/re797cb64/alto.csv')
zs=pd.read_csv('/tmp/e2/re797cb64/zona_x.csv',dtype=str).x.tolist();zx=np.array(zs,float)
x=np.r_[b.x,a.x];ly=np.log(np.r_[b.y,a.y]);u=np.log(x);uz=np.log(zx)
ms=[]
for k in ['mm_pow_n','mm_hill_inh','gen_haldane','hill_hill_inh','mm_hillinh_pow','haldane_sq']:
  o=out[k];ms.append((k,o['chi2']+2*o['k'],np.log(o['pred']),o['sdl']))
for d in [5,6,7]:
  V=np.vander(u,d+1);c,res,_,_=np.linalg.lstsq(V,ly,rcond=None);chi2=np.sum(((V@c-ly)/0.015)**2)
  Vz=np.vander(uz,d+1);C=np.linalg.inv(V.T@V)*0.015**2;sd=np.sqrt(np.einsum('ij,jk,ik->i',Vz,C,Vz))
  ms.append((f'poly{d}',chi2+2*(d+1),Vz@c,sd))
two=np.log(np.array([1.739,1.943,2.142,2.321,2.468,2.565,2.594,2.542,2.406,2.192,1.924,1.632,1.344,1.081,0.854]))
ms.append(('sum2_mminh',22.11,two,0.05*np.ones(15)))
aic=np.array([m[1] for m in ms]);w=np.exp(-(aic-aic.min())/2);w/=w.sum()
L=np.array([m[2] for m in ms]);S=np.array([m[3] for m in ms])
mu=w@L;var=w@(S**2+(L-mu)**2)
for m,wi in zip(ms,w): print(f'{m[0]:15s} w={wi:.3f} peak={np.exp(m[2]).max():.3f}')
print(np.round(np.exp(mu),3));print('sd%',np.round(100*np.sqrt(var),1))
print('unweighted mean',np.round(np.exp(L.mean(0)),3),'sd%',np.round(100*L.std(0),1))
sd=np.sqrt(var+0.02**2)  # extra structural margin
yv=np.exp(mu)
ans={'y':{s:float(v) for s,v in zip(zs,yv)},'sd':{s:float(v*q) for s,v,q in zip(zs,yv,sd)},
'nota':'Ajuste conjunto en log (error relativo 1.5%) de familias cinéticas: x/(K+x)^n, MM con inhibición tipo Hill (con/sin exponente), Haldane generalizado, denominador cúbico, Hill-Hill, suma de dos procesos MM-inhibidos, y polinomios log-log grado 5-7. Haldane simple descartado (pendiente alta ~-1.6, no -1). Promedio por pesos AIC en log; sd = dispersión entre modelos + paramétrica + 2% estructural.'}
json.dump(ans,open('/tmp/e2/re797cb64/resp2.json','w'),ensure_ascii=False,indent=1)
