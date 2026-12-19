import pandas as pd, networkx as nx, numpy as np
def load(f):
    d=pd.read_csv(f); return set(frozenset(x) for x in zip(d.u,d.v))
E1=load('vista_1.csv');E2=load('vista_2.csv');C=load('candidatos.csv')
print(len(E1),len(E2),len(E1&E2),len(C))
c1=C&E1;c2=C&E2;c0=C-E1-E2
print('cand in v1',len(c1),'in v2',len(c2),'none',len(c0))
print('E1 not in C',len(E1-C),'E2 not in C',len(E2-C))
for E,n in [(E1,'v1'),(E2,'v2')]:
    G=nx.Graph(); G.add_edges_from(tuple(e) for e in E)
    print(n,G.number_of_nodes(),nx.transitivity(G),nx.average_clustering(G))
    deg=np.array([d for _,d in G.degree()]); print(' deg mean',deg.mean(),'max',deg.max())
