import pandas as pd, numpy as np
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv')
A['nd']=A.resultado_mg_L=='ND'; A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce')
B['b']=B.resultado_ug_L/1000
print('B floor count',(B.resultado_ug_L==1.6).sum(), sorted(B.resultado_ug_L)[:15])
m=A.merge(B,on=['sitio','mes']); p=m[~m.nd].copy(); p['lr']=np.log(p.b/p.a)
for y,g in p.groupby(p.mes>12):
    print(y, g.lr.mean(), np.exp(g.lr.mean()), g.lr.std(), len(g))
    print(np.polyfit(np.log(g.a),np.log(g.b),1))
k={False:np.exp(p[p.mes<=12].lr.mean()),True:np.exp(p[p.mes>12].lr.mean())}
B['c']=B.b/np.where(B.mes>12,k[True],k[False])
M=pd.DataFrame(index=sorted(set(A.sitio)|set(B.sitio)),columns=range(1,25),dtype=object)
for r in A.itertuples(): M.loc[r.sitio,r.mes]=('nd' if r.nd else f'{r.a*1000:.0f}')+'a'
for r in B.itertuples():
    s=f'{r.c*1000:.0f}'+('*' if r.resultado_ug_L==1.6 else '')
    M.loc[r.sitio,r.mes]= (M.loc[r.sitio,r.mes]+'/'+s) if isinstance(M.loc[r.sitio,r.mes],str) else s
pd.set_option('display.width',300); pd.set_option('display.max_columns',30)
print(M.fillna('.').to_string())
