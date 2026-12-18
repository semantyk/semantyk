import pandas as pd, numpy as np
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv')
A['nd']=A.resultado_mg_L=='ND'; A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce')
M=A.merge(B,on=['sitio','mes']); M['b']=M.resultado_ug_L/1000
m=M[~M.nd].copy(); m['lr']=np.log(m.b/m.a)
print(m.groupby('mes').lr.agg(['mean','count','std']).round(3))
print(M[M.nd][['sitio','mes','b']].sort_values('mes').to_string())
for y in [1,2]:
  mm=m[(m.mes>12)==(y==2)]
  print(y,'logratio mean',mm.lr.mean(),'sd',mm.lr.std())
  # fit b = k*a + c
  X=np.c_[mm.a,np.ones(len(mm))]; print(np.linalg.lstsq(X,mm.b,rcond=None)[0])
  # log-log
  print('loglog',np.polyfit(np.log(mm.a),np.log(mm.b),1))
  r=mm.b-np.exp(mm.lr.mean())*mm.a; print('resid sd',r.std(), 'rel resid sd', (mm.lr-mm.lr.mean()).std())
