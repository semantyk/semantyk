import pandas as pd, numpy as np
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv')
A['nd']=A.resultado_mg_L=='ND'
A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce')
B['b']=B.resultado_ug_L/1000
k={1:2.54,2:0.581}
B['yr']=(B.mes>12)+1
B['c']=B.b/B.yr.map(k)
B=B[B.b>0.0016]
obs=pd.concat([A[~A.nd][['sitio','mes','a']].rename(columns={'a':'c'}),B[['sitio','mes','c']]])
obs['l']=np.log(obs.c)
g=obs.groupby(['sitio','mes']).l.mean().reset_index()
# use only sites with few censored
cnt=g.groupby('sitio').size(); good=cnt[cnt>=20].index
g=g[g.sitio.isin(good)]
g['d']=g.l-g.groupby('sitio').l.transform('mean')
g['moy']=(g.mes-1)%12+1
print(g.groupby('mes').d.mean().round(2).to_string())
print(g.groupby('moy').d.agg(['mean','count']).round(2))
# lag autocorrelation of d
w=g.pivot(index='sitio',columns='mes',values='d')
for lag in [1,2,3,6,12]:
    x=[];y=[]
    for t in range(1,25-lag):
        a=w[t];b=w[t+lag];msk=a.notna()&b.notna();x+=list(a[msk]);y+=list(b[msk])
    print(lag,np.corrcoef(x,y)[0,1].round(2),len(x))
print('year diff', (g[g.mes>12].groupby('sitio').l.mean()-g[g.mes<=12].groupby('sitio').l.mean()).describe())
