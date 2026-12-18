import pandas as pd, numpy as np
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv')
A['nd']=A.resultado_mg_L=='ND'; A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce')
M=A.merge(B,on=['sitio','mes']); m=M[~M.nd].copy()
m['r']=m.resultado_ug_L/m.a/1000
print(m.groupby('mes').r.agg(['median','count']))
for yr,g in m.groupby(m.mes>12):
    x=g.a.values;y=g.resultado_ug_L.values/1000
    print(yr, np.polyfit(x,y,1), np.polyfit(np.log(x),np.log(y),1))
    # log residual sd for ratio model
    print(' log ratio mean, sd', np.mean(np.log(y/x)), np.std(np.log(y/x),ddof=1), 'ratio sd',np.std(y/x))
    b,a0=np.polyfit(x,y,1); res=y-(a0+b*x); print(' lin resid sd',res.std(), 'rel', (res/(a0+b*x)).std())
print(np.sort(B.resultado_ug_L.values)[:80])
print(B[B.resultado_ug_L==1.6].groupby(B.mes>12).size())
