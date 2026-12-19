import pandas as pd, numpy as np
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv'); Al=pd.read_csv('alertas.csv')
A['nd']=A.resultado_mg_L=='ND'
A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce')
B['b']=B.resultado_ug_L/1000
print(B.resultado_ug_L.value_counts().head(10))
B['anio']=np.where(B.mes<=12,1,2)
print(B.groupby('anio').b.describe())
print(B[B.resultado_ug_L<5].groupby('anio').resultado_ug_L.describe())
m=A.merge(B,on=['sitio','mes']); mm=m[~m.nd].copy()
mm['lr']=np.log(mm.b/mm.a)
print(mm.groupby('mes').lr.agg(['mean','count']).round(2).T.to_string())
for y in [1,2]:
    s=mm[mm.anio==y]
    p=np.polyfit(np.log(s.a),np.log(s.b),1); r=np.log(s.b)-np.polyval(p,np.log(s.a))
    print(y,p,r.std(), s.lr.mean(), s.lr.std())
    # linear fit residuals
    p2=np.polyfit(s.a,s.b,1); r2=s.b-np.polyval(p2,s.a); print(' lin',p2, r2.std(), np.corrcoef(s.a,r2**2)[0,1])
# coverage per site-year
A['anio']=np.where(A.mes<=12,1,2)
cov=pd.DataFrame({'A':A.groupby(['sitio','anio']).size(),'B':B.groupby(['sitio','anio']).size()})
print(cov.T.to_string())
# alerts: which have A, B
Al['inA']=Al.set_index(['sitio','mes']).index.isin(A.set_index(['sitio','mes']).index)
Al['inB']=Al.set_index(['sitio','mes']).index.isin(B.set_index(['sitio','mes']).index)
print(pd.crosstab(Al.inA,Al.inB))
# months with neither
allidx=pd.MultiIndex.from_product([sorted(A.sitio.unique()),range(1,25)],names=['sitio','mes'])
have=set(A.set_index(['sitio','mes']).index)|set(B.set_index(['sitio','mes']).index)
print('missing',len([i for i in allidx if i not in have]))
