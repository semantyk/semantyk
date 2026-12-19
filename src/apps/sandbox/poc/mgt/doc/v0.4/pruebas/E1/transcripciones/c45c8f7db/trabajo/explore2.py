import pandas as pd, numpy as np
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv')
A['nd']=A.resultado_mg_L=='ND'
A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce')
B['b']=B.resultado_ug_L/1000
m=A.merge(B,on=['sitio','mes'])
m['r']=m.b/m.a
pd.set_option('display.max_rows',200,'display.width',200)
print(m.sort_values(['mes','sitio'])[['sitio','mes','a','b','r','nd']].to_string())
