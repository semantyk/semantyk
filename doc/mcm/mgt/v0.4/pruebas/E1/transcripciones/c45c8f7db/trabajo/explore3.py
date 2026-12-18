import pandas as pd, numpy as np
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv')
A['nd']=A.resultado_mg_L=='ND'
A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce')
B['b']=B.resultado_ug_L/1000
B['yr']=(B.mes>12)+1
print(B.groupby('yr').b.agg(['min','count']), (B.b==0.0016).groupby(B.yr).sum())
print(sorted(B.b)[:30])
m=A.merge(B,on=['sitio','mes']); m=m[~m.nd]
for y in [1,2]:
    s=m[m.yr==y]; x=np.log(s.a); z=np.log(s.b)
    p=np.polyfit(x,z,1); res=z-np.polyval(p,x)
    print(y,p,res.std(), 'k',np.exp((z-x).mean()), (z-x).std())
    # linear additive check
    p2=np.polyfit(s.a,s.b,1); print(' lin',p2, (s.b-np.polyval(p2,s.a)).std())
