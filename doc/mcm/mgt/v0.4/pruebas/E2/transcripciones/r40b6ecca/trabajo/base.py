import pandas as pd, numpy as np
d=pd.read_csv('candidatos.csv')
def load(f):
    x=pd.read_csv(f); return set(frozenset(t) for t in zip(x.u,x.v))
E1=load('vista_1.csv');E2=load('vista_2.csv')
nodes=sorted(set(d.u)|set(d.v)|set().union(*E1,*E2)); idx={n:i for i,n in enumerate(nodes)}
z=np.load('z.npy')
keep=[]
for u,v in zip(d.u,d.v):
    e=frozenset((u,v)); intra=z[idx[u]]==z[idx[v]]
    if e in E1 or intra: keep.append((u,v))
pd.DataFrame(keep,columns=['u','v']).to_csv('resp_base.csv',index=False); print(len(keep))
