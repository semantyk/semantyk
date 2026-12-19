import pandas as pd, numpy as np
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv')
A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce')
B['b']=B.resultado_ug_L/1000
f={1:2.54,2:0.581}
B['c']=B.b/np.where(B.mes<=12,f[1],f[2]); B.loc[B.resultado_ug_L==1.6,'c']=-1
sites=sorted(set(A.sitio)|set(B.sitio))
Ad={(s,m):v for s,m,v,r in zip(A.sitio,A.mes,A.a,A.resultado_mg_L)}
Bd={(s,m):v for s,m,v in zip(B.sitio,B.mes,B.c)}
for s in sites:
    row=[]
    for m in range(1,25):
        a=Ad.get((s,m),None); b=Bd.get((s,m),None)
        t=''
        if a is not None: t+= 'ND' if np.isnan(a) else f'{a*1000:.0f}'
        t+='/'
        if b is not None: t+= '<' if b<0 else f'{b*1000:.0f}'
        row.append(t if t!='/' else '--')
    print(s,' '.join(f'{x:>7}' for x in row))
