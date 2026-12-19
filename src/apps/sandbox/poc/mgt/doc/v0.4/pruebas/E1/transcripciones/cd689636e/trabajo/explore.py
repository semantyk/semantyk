import pandas as pd, numpy as np
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv'); al=pd.read_csv('alertas.csv')
print(A.resultado_mg_L.eq('ND').sum(), len(A))
A['nd']=A.resultado_mg_L.eq('ND'); A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce')
B['b']=B.resultado_ug_L/1000
print(B.b.describe())
m=A.merge(B,on=['sitio','mes'])
print(len(m), m.nd.sum())
mm=m[~m.nd]
mm['yr']=np.where(mm.mes<=12,1,2)
for y in [1,2]:
  d=mm[mm.yr==y]
  print(y,len(d),np.polyfit(d.a,d.b,1), np.corrcoef(d.a,d.b)[0,1], (d.b/d.a).median())
print(mm.sort_values('a').to_string())
print(m[m.nd].to_string())
allm=pd.MultiIndex.from_product([sorted(A.sitio.unique()),range(1,25)])
k=set(zip(A.sitio,A.mes))|set(zip(B.sitio,B.mes))
print('missing',len(allm)-len(k))
print('alerts in A',sum((s,mo) in set(zip(A.sitio,A.mes)) for s,mo in zip(al.sitio,al.mes)), 'in B',sum((s,mo) in set(zip(B.sitio,B.mes)) for s,mo in zip(al.sitio,al.mes)))
