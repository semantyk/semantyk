import pandas as pd, numpy as np
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv')
A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce'); B['b']=B.resultado_ug_L/1000
print(sorted(B.resultado_ug_L[B.resultado_ug_L>1.6])[:15])
print(B[B.resultado_ug_L==1.6].groupby(B.mes>12).size())
f={1:2.54,2:0.581}
rows=[]
sites=sorted(set(A.sitio)|set(B.sitio))
Ad={(s,m):(v) for s,m,v in zip(A.sitio,A.mes,A.resultado_mg_L)}
Bd={(s,m):v for s,m,v in zip(B.sitio,B.mes,B.b)}
for s in sites:
  line=[]
  for m in range(1,25):
    y=1 if m<=12 else 2
    a=Ad.get((s,m)); b=Bd.get((s,m))
    if b is not None: bs = ('<' if b<=0.0016 else '')+f"{b/f[y]*1000:.0f}"
    else: bs=''
    asx = '' if a is None else ('nd' if a=='ND' else f"{float(a)*1000:.0f}")
    line.append(f"{asx}/{bs}" if (asx or bs) else '--')
  print(s,' '.join(f"{x:>7}" for x in line))
