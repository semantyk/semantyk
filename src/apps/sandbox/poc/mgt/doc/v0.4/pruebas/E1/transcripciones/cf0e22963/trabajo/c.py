import pandas as pd, numpy as np
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv')
A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce')
B['b']=B.resultado_ug_L/1000
k={False:2.54,True:0.581}
B['bc']=B.b/np.where(B.mes>12,0.581,2.54)
B.loc[B.b<=0.0016,'bc']=np.nan
T=pd.DataFrame(index=sorted(A.sitio.unique()|set(B.sitio)) if False else sorted(set(A.sitio)|set(B.sitio)),columns=range(1,25),dtype=object)
for _,r in B.iterrows(): T.loc[r.sitio,r.mes]=('%.0f'%(r.bc*1000) if r.bc==r.bc else '<')
for _,r in A.iterrows():
    v=r.resultado_mg_L; s='ND' if v=='ND' else '%.0f'%(float(v)*1000)
    T.loc[r.sitio,r.mes]=(str(T.loc[r.sitio,r.mes])+'/' if isinstance(T.loc[r.sitio,r.mes],str) else '')+'A'+s
pd.set_option('display.width',300)
print(T.fillna('.').to_string())
