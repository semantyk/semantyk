import pandas as pd, numpy as np
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv'); al=pd.read_csv('alertas.csv')
A['nd']=A.resultado_mg_L=='ND'
A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce')
B['b']=B.resultado_ug_L/1000
m=A.merge(B,on=['sitio','mes'],how='inner')
print(len(A),len(B),len(m))
print(m[['a','b','nd']].describe())
mm=m[~m.nd]
print(len(mm))
print(np.polyfit(mm.a,mm.b,1))
print(np.corrcoef(mm.a,mm.b))
print(mm.assign(r=mm.b/mm.a).r.describe())
print(m[m.nd][['b']].describe())
mm=mm.copy();mm['yr']=(mm.mes>12)+1
for y in [1,2]:
    s=mm[mm.yr==y]; print(y,len(s),np.polyfit(s.a,s.b,1), (s.b/s.a).median())
# coverage
allk=pd.MultiIndex.from_product([sorted(set(A.sitio)|set(B.sitio)),range(1,25)])
ka=set(zip(A.sitio,A.mes)); kb=set(zip(B.sitio,B.mes))
print('none',sum(1 for k in allk if k not in ka and k not in kb))
print('alert keys in A',sum(1 for k in zip(al.sitio,al.mes) if k in ka),'in B',sum(1 for k in zip(al.sitio,al.mes) if k in kb),'neither',sum(1 for k in zip(al.sitio,al.mes) if k not in ka and k not in kb))
print(B.b.describe()); print((B.b<0).sum())
