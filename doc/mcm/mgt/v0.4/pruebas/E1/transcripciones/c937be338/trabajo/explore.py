import pandas as pd, numpy as np
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv'); al=pd.read_csv('alertas.csv')
print(A.resultado_mg_L.value_counts().head()); 
A['nd']=A.resultado_mg_L=='ND'; A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce')
print('ND',A.nd.sum(), A.a.describe())
print(B.resultado_ug_L.describe()); print((B.resultado_ug_L<=0).sum())
print('dupA',A.duplicated(['sitio','mes']).sum(),'dupB',B.duplicated(['sitio','mes']).sum())
M=A.merge(B,on=['sitio','mes'])
print('split',len(M), 'split ND',M.nd.sum())
m=M[~M.nd]
m=m.assign(b=m.resultado_ug_L/1000)
print(np.polyfit(m.a,m.b,1))
for y in [1,2]:
    mm=m[(m.mes>12)==(y==2)]
    print(y,len(mm),np.polyfit(mm.a,mm.b,1), (mm.b/mm.a).median())
print(m[['sitio','mes','a','b']].sort_values('a').to_string())
allk=set(zip(A.sitio,A.mes))|set(zip(B.sitio,B.mes))
print('covered',len(allk),'of',720)
alk=set(zip(al.sitio,al.mes)); print('alert covered',len(alk&allk), 'alertsA',len(alk&set(zip(A.sitio,A.mes))),'alertsB',len(alk&set(zip(B.sitio,B.mes))))
