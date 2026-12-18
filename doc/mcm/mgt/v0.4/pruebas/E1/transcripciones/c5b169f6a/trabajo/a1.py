import pandas as pd, numpy as np
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv'); al=pd.read_csv('alertas.csv')
A['nd']=A.resultado_mg_L=='ND'; A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce')
B['b']=B.resultado_ug_L/1000
m=A.merge(B,on=['sitio','mes'])
print(len(A),len(B),len(m), m.nd.sum())
p=m[~m.nd]
print(p[['a','b']].describe())
for yr,g in p.groupby(p.mes>12):
    X=np.c_[np.ones(len(g)),g.a]; c=np.linalg.lstsq(X,g.b,rcond=None)[0]; print('yr2' if yr else 'yr1',len(g),c, np.std(g.b-X@c))
print(m[m.nd][['sitio','mes','b']].describe())
print(B.b.describe()); print((B.b<0).sum())
# coverage
full=pd.MultiIndex.from_product([sorted(A.sitio.unique()|set(B.sitio)) if False else sorted(set(A.sitio)|set(B.sitio)),range(1,25)])
s=set(zip(A.sitio,A.mes))|set(zip(B.sitio,B.mes)); print('missing',720-len(s))
print('alerts in A',sum((r.sitio,r.mes) in set(zip(A.sitio,A.mes)) for r in al.itertuples()),'in B',sum((r.sitio,r.mes) in set(zip(B.sitio,B.mes)) for r in al.itertuples()),'none',sum((r.sitio,r.mes) not in s for r in al.itertuples()))
