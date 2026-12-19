import pandas as pd, numpy as np
D='/tmp/e1/c7e85a0a3/'
A=pd.read_csv(D+'lab_A.csv'); B=pd.read_csv(D+'lab_B.csv')
A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce')
B['y']=np.where(B.mes<=12,1,2); k={1:2.54,2:0.586}
B['c']=B.resultado_ug_L/1000/B.y.map(k); B.loc[B.resultado_ug_L==1.6,'c']=np.nan
xa={(r.sitio,r.mes):np.log(r.a) for _,r in A.dropna().iterrows()}
xb={(r.sitio,r.mes):np.log(r.c) for _,r in B.dropna().iterrows()}
sites=sorted(A.sitio.unique())
for h in [1,2]:
  for nm,(p,q) in {'AA':(xa,xa),'BB':(xb,xb),'AB':(xa,xb)}.items():
    df=[p[(s,m)]-q[(s,m+h)] for s in sites for m in range(1,25-h) if (s,m) in p and (s,m+h) in q and (m<=12)==(m+h<=12)]
    print(h,nm,len(df),round(0.5*np.mean(np.square(df)),4), round(0.5*np.median(np.square(df))/0.2275,4))
