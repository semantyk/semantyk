import pandas as pd, numpy as np, sys
L,U,N,XL,XU,XN,names=pd.read_pickle('feats.pkl')
postU=pd.read_pickle(sys.argv[1]); th=float(sys.argv[2]); out=sys.argv[3]
O1=[e for e in L if e not in set()]  # placeholder
c=pd.read_csv('candidatos.csv'); v2=set(frozenset(x) for x in zip(*[pd.read_csv('vista_2.csv')[k] for k in 'uv']))
Ls=set(L); Us={e:p for e,p in zip(U,postU)}
extra={}
if len(sys.argv)>4:
    postN=pd.read_pickle(sys.argv[4]); thN=float(sys.argv[5]); extra={e:p for e,p in zip(N,postN)}
rows=[]
for u,v in zip(c.u,c.v):
    e=frozenset((u,v))
    if e in Ls or Us.get(e,0)>th or extra.get(e,0)>(thN if extra else 9): rows.append((u,v))
pd.DataFrame(rows,columns=['u','v']).to_csv(out,index=False); print(len(rows))
