import pandas as pd, numpy as np
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv'); al=pd.read_csv('alertas.csv')
A['nd']=A.resultado_mg_L=='ND'; A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce')
m=A.merge(B,on=['sitio','mes'])
m['lr']=np.log(m.resultado_ug_L/1000/m.a)
print(m.groupby('mes').agg(n=('lr','size'),lr=('lr','mean'),nd=('nd','sum')))
print(m[m.nd|(m.resultado_ug_L==1.6)].sort_values('mes').to_string())
for y,(lo,hi) in enumerate([(1,12),(13,24)],1):
  s=m[(m.mes>=lo)&(m.mes<=hi)&~m.nd&(m.resultado_ug_L>1.6)]
  print(y,len(s),np.exp(s.lr.mean()),s.lr.std(), np.polyfit(np.log(s.a),np.log(s.resultado_ug_L/1000),1))
  # linear fit
  print(np.polyfit(s.a,s.resultado_ug_L/1000,1))
B['y']=np.where(B.mes<=12,1,2)
print(B.groupby('y').apply(lambda d:((d.resultado_ug_L==1.6).sum(),len(d),d[d.resultado_ug_L>1.6].resultado_ug_L.min())))
A['y']=np.where(A.mes<=12,1,2)
print(A.groupby('y').apply(lambda d:(d.nd.sum(),len(d))))
# A error: check replicate? none. log sd of A? unknown
