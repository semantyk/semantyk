import pandas as pd, networkx as nx, numpy as np, random
def load(f):
    d=pd.read_csv(f); return set(frozenset(x) for x in zip(d.u,d.v))
E1=load('vista_1.csv');E2=load('vista_2.csv');C=load('candidatos.csv')
G1=nx.Graph(); G1.add_edges_from(tuple(e) for e in E1)
G2=nx.Graph(); G2.add_edges_from(tuple(e) for e in E2)
nodes=sorted(set(G1)|set(G2)); G1.add_nodes_from(nodes)
def feat(e,G,loo):
    u,v=tuple(e)
    cn=len((set(G[u])-{v})&(set(G[v])-{u}))
    du=G.degree(u)-(1 if loo and G.has_edge(u,v) else 0); dv=G.degree(v)-(1 if loo and G.has_edge(u,v) else 0)
    return cn,du,dv
groups={'both':E1&E2,'v1only':E1-E2,'v2only':E2-E1,'none':C-E1-E2}
random.seed(0)
rnd=set()
while len(rnd)<2000:
    u,v=random.sample(nodes,2); e=frozenset((u,v))
    if e not in E1 and e not in E2: rnd.add(e)
groups['random']=rnd
for n,g in groups.items():
    f1=np.array([feat(e,G1,True) for e in g]); f2=np.array([feat(e,G2,True) for e in g])
    print(n,len(g),'cn1>=1 %.3f cn1 mean %.2f | cn2>=1 %.3f cn2 mean %.2f | deg1 %.1f deg2 %.1f'%((f1[:,0]>=1).mean(),f1[:,0].mean(),(f2[:,0]>=1).mean(),f2[:,0].mean(),f1[:,1:].mean(),f2[:,1:].mean()))
