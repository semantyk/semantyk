import pandas as pd, networkx as nx, numpy as np, random
def load(f):
    d=pd.read_csv(f); return set(frozenset(x) for x in zip(d.u,d.v))
v1=load('vista_1.csv'); v2=load('vista_2.csv'); c=pd.read_csv('candidatos.csv')
cs=[frozenset(x) for x in zip(c.u,c.v)]
nodes=sorted(set(c.u)|set(c.v)|set(x for e in v1|v2 for x in e))
G1=nx.Graph([tuple(e) for e in v1]); G1.add_nodes_from(nodes)
G2=nx.Graph([tuple(e) for e in v2]); G2.add_nodes_from(nodes)
def feat(p):
    u,v=tuple(p)
    n1u,n1v=set(G1[u]),set(G1[v]); n2u,n2v=set(G2[u]),set(G2[v])
    return dict(cn1=len(n1u&n1v),cn2=len(n2u&n2v),d1=G1.degree(u)+G1.degree(v),d2=G2.degree(u)+G2.degree(v),dmin1=min(G1.degree(u),G1.degree(v)))
rows=[]
for p in cs:
    g='v1' if p in v1 else ('v2' if p in v2 else 'none'); f=feat(p); f['g']=g; rows.append(f)
random.seed(0)
for _ in range(2000):
    u,v=random.sample(nodes,2); p=frozenset((u,v))
    if p in v1 or p in v2: continue
    f=feat(p); f['g']='rand'; rows.append(f)
for p in random.sample(sorted(v1&v2,key=sorted),500):
    f=feat(p); f['g']='both'; rows.append(f)
df=pd.DataFrame(rows)
print(df.groupby('g').mean())
for col in ['cn1','cn2']:
    print(col); print(pd.crosstab(df.g,df[col].clip(upper=6),normalize='index').round(3))
df.to_pickle('df.pkl')
