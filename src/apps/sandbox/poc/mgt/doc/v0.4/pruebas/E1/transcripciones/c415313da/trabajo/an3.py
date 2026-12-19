import pandas as pd, numpy as np, scipy.stats as st
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv')
A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce')
B['b']=B.resultado_ug_L/1000
M=A.merge(B,on=['sitio','mes']); m=M[(M.a.notna())&(M.resultado_ug_L!=1.6)].copy()
m['yr']=np.where(m.mes<=12,1,2); m['lr']=np.log(m.b/m.a)
for y,g in m.groupby('yr'):
    r=g.lr-g.lr.mean()
    print(y,'corr resid vs log a',st.spearmanr(np.log(g.a),r))
    lo=g.a<0.025; print(' sd low',r[lo].std(),lo.sum(),' sd high',r[~lo].std())
    print(' median ratio',np.exp(g.lr.median()),'mean ratio-based', (g.b.sum()/g.a.sum()))
m['res']=m.lr-m.groupby('yr').lr.transform('mean')
print(m.groupby('sitio').res.agg(['mean','count']).round(3).T.to_string())
g=m.groupby('sitio').res
print(st.f_oneway(*[x.values for _,x in g if len(x)>1]))
