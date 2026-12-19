import pandas as pd, numpy as np
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv')
A['nd']=A.resultado_mg_L=='ND'; A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce')
M=A.merge(B,on=['sitio','mes']); m=M[~M.nd].copy()
m['lr']=np.log(m.resultado_ug_L/1000/m.a); m['yr']=(m.mes>12)+1
print(m.groupby(['sitio','yr']).lr.agg(['mean','count']).unstack())
f={1:np.exp(0.932),2:np.exp(-0.543)}
B['yr']=(B.mes>12)+1; B['bc']=B.resultado_ug_L/1000/B.yr.map(f); B['cens']=B.resultado_ug_L==1.6
pd.set_option('display.width',250)
tab=pd.DataFrame(index=sorted(set(A.sitio)|set(B.sitio)),columns=range(1,25),dtype=object)
for r in A.itertuples(): tab.loc[r.sitio,r.mes]='ND' if r.nd else f'{r.a*1000:.0f}'
for r in B.itertuples():
    s='<' if r.cens else f'{r.bc*1000:.0f}'
    v=tab.loc[r.sitio,r.mes]
    tab.loc[r.sitio,r.mes]= (v+'/' if isinstance(v,str) else '')+'b'+s
print(tab.fillna('.').to_string())
