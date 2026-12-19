import pandas as pd, numpy as np
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv'); Al=pd.read_csv('alertas.csv')
A['nd']=A.resultado_mg_L=='ND'; A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce')
B['b']=B.resultado_ug_L/1000
print(B.b.describe()); print(A.a.describe())
m=A.merge(B,on=['sitio','mes'])
print(len(m), m.nd.sum())
mm=m[~m.nd]
print(np.polyfit(mm.a,mm.b,1), np.corrcoef(mm.a,mm.b))
print(mm[['sitio','mes','a','b']].to_string())
print(m[m.nd][['sitio','mes','b']].to_string())
# coverage
allk=set((s,mm_) for s in A.sitio.unique() for mm_ in range(1,25))
print(len(set(zip(A.sitio,A.mes))|set(zip(B.sitio,B.mes))))
k=set(zip(Al.sitio,Al.mes)); print(len(k&set(zip(A.sitio,A.mes))), len(k&set(zip(B.sitio,B.mes))))
