import pandas as pd, numpy as np
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv')
A['nd']=A.resultado_mg_L=='ND'; A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce')
B['b']=B.resultado_ug_L/1000
m=A.merge(B,on=['sitio','mes']); mm=m[~m.nd].copy()
mm['lr']=np.log(mm.b/mm.a)
print(mm.groupby('mes').lr.agg(['mean','count','std']).round(3))
for y,g in mm.groupby(mm.mes>12):
    print(y, np.exp(g.lr.mean()), g.lr.std(), np.polyfit(g.a,g.b,1))
    # linear through origin and additive
    print(' ratio of sums', g.b.sum()/g.a.sum())
print((B.b==0.0016).sum(), sorted(B.b.unique())[:10])
print(B[B.b<0.003].groupby(B.mes>12).size())
