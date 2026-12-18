import pandas as pd, numpy as np
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv')
A['nd']=A.resultado_mg_L=='ND'; A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce')
B['b']=B.resultado_ug_L/1000
m=A.merge(B,on=['sitio','mes']); p=m[~m.nd].copy(); p['r']=p.b/p.a
pd.set_option('display.width',200)
print(p.sort_values('mes')[['sitio','mes','a','b','r']].to_string())
print(m[m.nd].sort_values('mes')[['sitio','mes','b']].to_string())
