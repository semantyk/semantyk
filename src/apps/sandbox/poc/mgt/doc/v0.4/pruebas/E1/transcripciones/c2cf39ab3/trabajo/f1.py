import numpy as np, pandas as pd
C=np.concatenate([np.load(f'D_{s}.npy') for s in (31,32,33,41,42,43)])
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv'); AL=pd.read_csv('alertas.csv')
sites=sorted(set(A.sitio)|set(B.sitio)); si={s:i for i,s in enumerate(sites)}
Y=np.stack([C[:,si[r.sitio],r.mes-1]>0.03 for r in AL.itertuples()],1)  # samples x 150
p=Y.mean(0)
for th in np.arange(0.2,0.65,0.05):
    pred=p>th; tp=(Y&pred).sum(1); f1=2*tp/(pred.sum()+Y.sum(1))
    print(round(th,2),pred.sum(),round(f1.mean(),4))
