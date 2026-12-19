import pandas as pd, numpy as np
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv')
A['nd']=A.resultado_mg_L=='ND'; A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce')
B['b']=B.resultado_ug_L/1000
m=A.merge(B,on=['sitio','mes']); p=m[~m.nd].copy(); p['lr']=np.log(p.b/p.a)
p['y']=p.mes>12; p['lvl']=np.log(p.a)
p['res']=p.lr-p.groupby('y').lr.transform('mean')
p['bin']=pd.qcut(p.a,3)
print(p.groupby('bin').res.std())
# absolute diff
k=p.groupby('y').lr.transform(lambda s: np.exp(s.mean()))
p['d']=p.b/k-p.a
print(p.groupby('bin').d.std())
# seasonality
B['c']=np.log(B.b/np.where(B.mes>12,0.581,2.54)); X=B[B.resultado_ug_L>1.6].copy()
X['dev']=X.c-X.groupby('sitio').c.transform('mean'); X['cm']=(X.mes-1)%12+1
print(X.groupby('cm').dev.mean().round(2).to_dict())
print(X.groupby('mes').dev.mean().round(2).to_dict())
# lag-1 autocorr of deviations
P=X.pivot(index='sitio',columns='mes',values='dev')
v=[];
for l in [1,2,3,6,12]:
    a=P.iloc[:,:-l].values.ravel(); b=P.iloc[:,l:].values.ravel(); ok=~np.isnan(a)&~np.isnan(b); print(l,np.corrcoef(a[ok],b[ok])[0,1], ok.sum())
print(X.dev.std())
