import pandas as pd, numpy as np
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv')
A['nd']=A.resultado_mg_L=='ND'
A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce')
B['b']=B.resultado_ug_L/1000
k={1:2.54,2:0.581}
B['yr']=(B.mes>12)+1
B['c']=B.b/B.yr.map(k)
B['cens']=B.b<=0.0016
sites=sorted(set(A.sitio)|set(B.sitio))
grid=pd.DataFrame(index=sites,columns=range(1,25),dtype=object)
for s in sites:
    for t in range(1,25):
        ra=A[(A.sitio==s)&(A.mes==t)]; rb=B[(B.sitio==s)&(B.mes==t)]
        txt=''
        if len(ra): txt+= 'ND' if ra.nd.iloc[0] else f"{ra.a.iloc[0]*1000:.0f}"
        if len(rb): txt+= '/'+( '<' if rb.cens.iloc[0] else '')+f"{rb.c.iloc[0]*1000:.0f}"
        grid.loc[s,t]=txt or '.'
pd.set_option('display.width',300,'display.max_columns',30)
print(grid.to_string())
