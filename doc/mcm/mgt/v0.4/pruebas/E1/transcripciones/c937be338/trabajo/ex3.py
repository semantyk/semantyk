import pandas as pd, numpy as np
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv'); al=pd.read_csv('alertas.csv')
A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce')
B['b']=B.resultado_ug_L/1000
B['bc']=np.where(B.mes<=12,B.b/np.exp(0.932),B.b/np.exp(-0.543))
alk=set(zip(al.sitio,al.mes))
for s in sorted(A.sitio.unique()|set() if False else set(A.sitio)|set(B.sitio)):
    row=[]
    for mth in range(1,25):
        a=A[(A.sitio==s)&(A.mes==mth)]; b=B[(B.sitio==s)&(B.mes==mth)]
        t=''
        if len(a): t+= ('ND' if np.isnan(a.a.iloc[0]) else f"{a.a.iloc[0]*1000:.0f}")
        if len(b): t+= '/'+(f"{b.bc.iloc[0]*1000:.0f}" if b.b.iloc[0]>0.0016 else '<')
        if (s,mth) in alk: t+='*'
        row.append(f"{t:>8}")
    print(s,''.join(row))
