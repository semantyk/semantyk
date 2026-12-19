import pandas as pd, numpy as np
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv')
A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce')
B['y']=np.where(B.mes<=12,1,2); k={1:2.55,2:0.579}
B['c']=B.resultado_ug_L/1000/B.y.map(k); B.loc[B.resultado_ug_L==1.6,'c']=np.nan
d={}
for _,r in A.dropna().iterrows(): d.setdefault((r.sitio,r.mes),[]).append(np.log(r.a))
for _,r in B.dropna().iterrows(): d.setdefault((r.sitio,r.mes),[]).append(np.log(r.c))
x={kk:np.mean(v) for kk,v in d.items()}
sites=sorted(A.sitio.unique())
# only sites with few censored
good=[s for s in sites if sum((s,m) in x for m in range(1,25))>=20]
print(good)
for h in range(1,15):
    diffs=[x[(s,m)]-x[(s,m+h)] for s in good for m in range(1,25-h) if (s,m) in x and (s,m+h) in x]
    print(h,len(diffs),round(0.5*np.mean(np.square(diffs)),4))
# site-level
for s in good:
    v=[x.get((s,m),np.nan) for m in range(1,25)]
    print(s, np.round(np.nanmean(v[:12]),2), np.round(np.nanmean(v[12:]),2), np.round(np.nanstd(v),2))
