import pandas as pd, numpy as np
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv'); al=pd.read_csv('alertas.csv')
A['nd']=A.resultado_mg_L=='ND'
A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce')
print(A.describe()); print(B.describe())
print('dupA',A.duplicated(['sitio','mes']).sum(),'dupB',B.duplicated(['sitio','mes']).sum())
m=A.merge(B,on=['sitio','mes'])
print('paired',len(m),'paired ND',m.nd.sum())
mm=m[~m.nd]
print(np.corrcoef(mm.a,mm.resultado_ug_L))
import numpy.polynomial.polynomial as P
print(np.polyfit(mm.a*1000,mm.resultado_ug_L,1))
mm=mm.assign(r=mm.resultado_ug_L/(mm.a*1000))
print(mm.sort_values('r').to_string())
print(m[m.nd].resultado_ug_L.describe())
allm=set(zip(A.sitio,A.mes))|set(zip(B.sitio,B.mes))
print('covered',len(allm),'of 720')
print('alert covered', sum((s,mo) in allm for s,mo in zip(al.sitio,al.mes)))
print(B.resultado_ug_L.sort_values().values)
