import pandas as pd, numpy as np
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv')
A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce')
M=A.merge(B,on=['sitio','mes']); M['b']=M.resultado_ug_L/1000
m=M[M.a.notna()].copy(); m['y']=(m.mes>12)+1; m['lr']=np.log(m.b/m.a)
m['res']=m.lr-m.groupby('y').lr.transform('mean')
m['g']=pd.qcut(np.sqrt(m.a*m.b),4)
print(m.groupby(['g']).res.agg(['std','count']))
print(m.groupby(['y']).res.agg(['std','count']))
# differences additive
m['k']=np.exp(m.groupby('y').lr.transform('mean'))
m['d']=m.b/m.k-m.a
print(m.groupby('g').d.agg(['std']))
print(B[B.mes>12].resultado_ug_L.sort_values().values[60:100])
