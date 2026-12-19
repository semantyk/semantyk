import pandas as pd, numpy as np
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv'); Al=pd.read_csv('alertas.csv')
A['nd']=A.resultado_mg_L=='ND'
A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce')
B['b']=B.resultado_ug_L/1000
print(A.nd.sum(), len(A), len(B))
print(A.a.describe()); print(B.b.describe())
m=A.merge(B,on=['sitio','mes'])
print('split',len(m), m.nd.sum())
m['anio']=np.where(m.mes<=12,1,2)
mm=m[~m.nd]
for y in [1,2]:
    s=mm[mm.anio==y]
    print(y,len(s), np.polyfit(s.a,s.b,1), (s.b/s.a).median(), (s.b-s.a).median())
print(m.sort_values('a').to_string())
# coverage
allm=pd.MultiIndex.from_product([sorted(A.sitio.unique()),range(1,25)])
print(B.sitio.nunique(), A.sitio.nunique())
print(B.b.min(), (B.b<=0).sum())
