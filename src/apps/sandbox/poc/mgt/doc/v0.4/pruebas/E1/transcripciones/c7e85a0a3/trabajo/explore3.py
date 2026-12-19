import pandas as pd, numpy as np
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv')
A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce')
B['anio']=np.where(B.mes<=12,1,2)
print(B[B.resultado_ug_L<8].groupby('anio').resultado_ug_L.apply(lambda s: sorted(s.round(2).tolist())).to_string())
k={1:np.exp(0.932),2:np.exp(-0.543)}
B['bc']=B.resultado_ug_L/1000/B.anio.map(k)
B.loc[B.resultado_ug_L==1.6,'bc']=np.nan
grid=pd.DataFrame(index=sorted(A.sitio.unique()),columns=range(1,25),dtype=object)
for _,r in A.iterrows(): grid.loc[r.sitio,r.mes]=('ND' if pd.isna(r.a) else f"{r.a*1000:.0f}")+'a'
for _,r in B.iterrows():
    v='<' if r.resultado_ug_L==1.6 else f"{r.bc*1000:.0f}"
    g=grid.loc[r.sitio,r.mes]
    grid.loc[r.sitio,r.mes]=(g+'/' if isinstance(g,str) else '')+v
pd.set_option('display.width',300)
print(grid.fillna('.').to_string())
