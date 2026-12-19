import pandas as pd, numpy as np
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv'); al=pd.read_csv('alertas.csv')
A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce')
f={1:2.54,2:0.581}
B['b']=B.resultado_ug_L/1000/np.where(B.mes<=12,f[1],f[2])
B.loc[B.resultado_ug_L==1.6,'b']=-1
d={}
for r in A.itertuples(): d.setdefault((r.sitio,r.mes),{})['A']=r.a
for r in B.itertuples(): d.setdefault((r.sitio,r.mes),{})['B']=r.b
als=set(zip(al.sitio,al.mes))
for s in sorted(set(A.sitio)|set(B.sitio)):
  row=[]
  for mo in range(1,25):
    x=d.get((s,mo),{})
    a=x.get('A','');b=x.get('B','')
    def fm(v):
      if v=='' : return ''
      if isinstance(v,float) and np.isnan(v): return 'ND'
      if v==-1: return '<B'
      return '%.0f'%(v*1000)
    t=fm(a)+('/' if a!='' and b!='' else '')+fm(b)
    if t=='': t='--'
    if (s,mo) in als: t+='*'
    row.append(t)
  print(s,' '.join('%-8s'%t for t in row))
