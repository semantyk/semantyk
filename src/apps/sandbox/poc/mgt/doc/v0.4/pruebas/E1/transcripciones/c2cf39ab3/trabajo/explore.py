import pandas as pd, numpy as np
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv'); Al=pd.read_csv('alertas.csv')
print(A.resultado_mg_L.value_counts().head()); 
A['nd']=A.resultado_mg_L=='ND'; A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce')
print('A nd',A.nd.sum(), 'n',len(A))
print(B.describe())
print((B.resultado_ug_L<=0).sum(), B.resultado_ug_L.sort_values().head(20).values)
M=A.merge(B,on=['sitio','mes'])
print('split',len(M), 'split nd',M.nd.sum())
m=M[~M.nd]
print(np.corrcoef(m.a, m.resultado_ug_L))
x=m.a.values; y=m.resultado_ug_L.values
print(np.polyfit(x,y,1))
print(np.polyfit(np.log(x),np.log(y),1))
for s,g in m.groupby('sitio'):
    pass
m=m.assign(r=y/x/1000, mes2=m.mes)
print(m.groupby(m.mes>12).r.median())
print(m.groupby('sitio').r.median())
print(m[['sitio','mes','a','resultado_ug_L','r']].sort_values('a').to_string())
print(M[M.nd][['sitio','mes','resultado_ug_L']])
# coverage
allc=pd.MultiIndex.from_product([sorted(set(A.sitio)|set(B.sitio)),range(1,25)])
ka=set(zip(A.sitio,A.mes)); kb=set(zip(B.sitio,B.mes))
print('none', sum(1 for k in allc if k not in ka and k not in kb))
ka2=set(zip(Al.sitio,Al.mes))
print('alerts A only',sum(1 for k in ka2 if k in ka and k not in kb),'B only',sum(1 for k in ka2 if k in kb and k not in ka),'both',sum(1 for k in ka2 if k in kb and k in ka),'none',sum(1 for k in ka2 if k not in kb and k not in ka))
