import pandas as pd, numpy as np
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv')
A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce'); B['b']=B.resultado_ug_L/1000
m=A.merge(B,on=['sitio','mes']).dropna(); m['y']=np.where(m.mes<=12,1,2)
m['lr']=np.log(m.b/m.a)
for thr in [0.01,0.015,0.02,0.03]:
  print(thr, m[m.a>thr].groupby('y').lr.agg(['mean','std','count']).round(4).values.tolist())
m['res']=m.lr-m.groupby('y').lr.transform('mean')
print(m.groupby('sitio').res.agg(['mean','count']).round(3).T.to_string())
print(sorted(B[(B.mes>12)].resultado_ug_L)[60:75])
# sd vs level
m['lv']=pd.qcut(m.a,4)
print(m.groupby('lv').res.std())
