import pandas as pd, numpy as np
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv')
A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce')
B['b']=B.resultado_ug_L/1000
K1,K2=np.exp(0.93),np.exp(-0.545)
B['bc']=B.b/np.where(B.mes>12,K2,K1); B.loc[B.b<=0.0016,'bc']=np.nan
d=pd.merge(A[['sitio','mes','a']],B[['sitio','mes','bc']],on=['sitio','mes'],how='outer')
d['x']=np.exp(np.nanmean(np.log(d[['a','bc']].values),axis=1))
d=d.dropna(subset=['x']); d['y']=(d.mes>12).astype(int); d['moy']=(d.mes-1)%12+1
d['lx']=np.log(d.x)
d['res']=d.lx-d.groupby(['sitio','y']).lx.transform('mean')
print(d.groupby('moy').res.agg(['mean','count']).round(3))
print(d.groupby(['sitio','y']).lx.agg(['mean','std','count']).unstack().round(2))
print(d.res.std())
