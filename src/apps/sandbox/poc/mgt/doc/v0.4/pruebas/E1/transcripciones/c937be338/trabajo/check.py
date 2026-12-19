import numpy as np, pandas as pd, json
X=np.load('X.npy')  # simple log estimates (uncensored only), calib 0.932/-0.543
r=json.load(open('resp1.json')); al=pd.read_csv('alertas.csv')
sites=[f"S{i:02d}" for i in range(1,31)]
dis=0
for a,row in zip(r['alertas'],al.itertuples()):
    v=X[sites.index(row.sitio),row.mes-1]
    simple= (not np.isnan(v)) and np.exp(v)>0.03
    if simple!=a['alerta']: dis+=1; print('disagree',row.sitio,row.mes,np.exp(v),a['alerta'])
print('disagree',dis)
for d in r['medias']:
    i=sites.index(d['sitio']); y=d['anio']; v=X[i,(y-1)*12:y*12]
    n=np.isnan(v).sum()
    if n<=2:
        s=np.mean(np.exp(v[~np.isnan(v)]))
        if abs(s/d['media_mg_L']-1)>0.05: print(d, 'simple',round(s,5),'nmiss',n)
