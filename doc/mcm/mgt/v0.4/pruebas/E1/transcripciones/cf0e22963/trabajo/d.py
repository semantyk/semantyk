import pandas as pd, numpy as np
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv')
A['nd']=A.resultado_mg_L=='ND'; A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce')
B['b']=B.resultado_ug_L/1000
m=A.merge(B,on=['sitio','mes']); mm=m[~m.nd].copy()
mm['y']=(mm.mes>12).astype(int)
mm['lr']=np.log(mm.b/mm.a); mm['la']=np.log(mm.a)
for y,g in mm.groupby('y'):
    print(y, np.polyfit(g.la,g.lr,1), len(g))
    g=g.assign(q=pd.qcut(g.a,3))
    print(g.groupby('q').lr.agg(['mean','std','count']))
    # additive residual
    k=np.exp(g.lr.mean()); r=g.b/k-g.a
    print(g.assign(r=r).groupby('q').r.agg(['mean','std']))
print(mm.groupby(['sitio','y']).lr.mean().unstack().round(2))
# B value digits
print(B.resultado_ug_L.head(30).tolist())
print(A.resultado_mg_L.head(30).tolist())
