import pandas as pd, numpy as np
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv')
A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce'); B['b']=B.resultado_ug_L/1000
B['bc']=B.b/np.where(B.mes>12,0.59,2.59); B.loc[B.b<=0.0016,'bc']=np.nan
d=pd.merge(A[['sitio','mes','a']],B[['sitio','mes','bc']],on=['sitio','mes'],how='outer')
d['lx']=np.log(np.where(d.a.notna(),d.a,d.bc)); d=d.dropna(subset=['lx'])
d['y']=(d.mes>12).astype(int)
for s,g in d.groupby('sitio'):
    if len(g)<18: continue
    X=np.column_stack([1-g.y,g.y,np.cos(2*np.pi*g.mes/12),np.sin(2*np.pi*g.mes/12)])
    c,res,_,_=np.linalg.lstsq(X,g.lx,rcond=None)
    r=g.lx-X@c
    print(s,len(g),np.round(c,2),'amp %.2f ph %4.0f sd %.2f'%(np.hypot(c[2],c[3]),np.degrees(np.arctan2(c[3],c[2])),r.std()))
