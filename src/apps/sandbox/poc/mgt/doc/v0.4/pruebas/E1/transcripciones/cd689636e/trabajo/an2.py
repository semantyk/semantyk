import pandas as pd, numpy as np
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv')
A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce'); B['b']=B.resultado_ug_L/1000
m=A.merge(B,on=['sitio','mes']).dropna()
m['lr']=np.log(m.b/m.a)
print(m.groupby('mes').lr.agg(['mean','count','std']).round(3).to_string())
for y,d in m.groupby(m.mes>12):
  p=np.polyfit(np.log(d.a),np.log(d.b),1); print(y,p, 'resid sd',np.std(np.log(d.b)-np.polyval(p,np.log(d.a))), 'lr sd', d.lr.std(), 'mean lr',d.lr.mean(), np.exp(d.lr.mean()))
  # linear resid
  q=np.polyfit(d.a,d.b,1); r=d.b-np.polyval(q,d.a); print(' lin resid', np.std(r), 'rel', np.std(r/d.b))
print((B.resultado_ug_L==1.6).sum(), sorted(B.resultado_ug_L)[:40])
print(B.groupby(B.mes>12).b.describe())
