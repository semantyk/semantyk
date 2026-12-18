import pandas as pd, numpy as np
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv')
A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce')
f={1:2.54,2:0.581}
B['b']=B.resultado_ug_L/1000/np.where(B.mes<=12,f[1],f[2])
B.loc[B.resultado_ug_L==1.6,'b']=np.nan
X=pd.concat([A[['sitio','mes','a']].rename(columns={'a':'v'}),B[['sitio','mes','b']].rename(columns={'b':'v'})]).dropna()
X['l']=np.log(X.v)
g=X.groupby(['sitio','mes']).l.mean().unstack()
# sites mostly detected
good=g.notna().sum(1)>=20
G=g[good]
print(G.index.tolist())
R=G.sub(G.mean(1),axis=0)
print(R.mean().round(2).to_string())
# variogram
for h in range(1,13):
  dd=(G.shift(-h,axis=1)-G).values.ravel(); dd=dd[~np.isnan(dd)]
  print(h, round(0.5*np.mean(dd**2),4), len(dd))
print('total var',np.nanvar(R.values))
