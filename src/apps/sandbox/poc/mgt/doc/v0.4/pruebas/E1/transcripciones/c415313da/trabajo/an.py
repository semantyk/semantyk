import pandas as pd, numpy as np
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv'); Al=pd.read_csv('alertas.csv')
A['nd']=A.resultado_mg_L=='ND'; A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce')
B['b']=B.resultado_ug_L/1000
print(A.nd.sum(), A.a.describe()); print(B.b.describe())
print(B.b.sort_values().head(20).values)
M=A.merge(B,on=['sitio','mes'])
print(len(M))
m=M[~M.nd]
print(np.polyfit(m.a,m.b,1), (m.b/m.a).describe())
print(M[M.nd][['sitio','mes','b']])
import scipy.stats as st
print(st.linregress(m.a,m.b))
print(m[['sitio','mes','a','b']].sort_values('a').to_string())
# coverage
allc=pd.MultiIndex.from_product([sorted(set(A.sitio)|set(B.sitio)),range(1,25)])
k=set(zip(A.sitio,A.mes))|set(zip(B.sitio,B.mes))
print('missing',len(allc)-len(k))
print('alerts in A',sum((s,mm) in set(zip(A.sitio,A.mes)) for s,mm in zip(Al.sitio,Al.mes)),'in B',sum((s,mm) in set(zip(B.sitio,B.mes)) for s,mm in zip(Al.sitio,Al.mes)), 'none', sum((s,mm) not in k for s,mm in zip(Al.sitio,Al.mes)))
m=m.copy(); m['yr']=np.where(m.mes<=12,1,2); m['r']=m.b/m.a
for y,g in m.groupby('yr'):
    print(y,len(g),np.exp(np.log(g.r).mean()),np.log(g.r).std(), st.linregress(g.a,g.b), st.linregress(np.log(g.a),np.log(g.b)))
    print(g.groupby('mes').r.mean().round(2).to_dict())
print(sorted(B.b[B.b<0.005].round(5).tolist()))
print((B.b==0.0016).sum())
B['yr']=np.where(B.mes<=12,1,2); print(B.groupby('yr').b.describe())
print(B[B.b==0.0016].groupby('yr').size())
