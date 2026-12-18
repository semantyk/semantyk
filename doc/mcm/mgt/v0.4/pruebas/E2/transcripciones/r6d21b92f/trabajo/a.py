import pandas as pd, networkx as nx, numpy as np
v1=pd.read_csv('vista_1.csv'); v2=pd.read_csv('vista_2.csv'); c=pd.read_csv('candidatos.csv')
f=lambda d:set(frozenset(x) for x in zip(d.u,d.v))
E1,E2,C=f(v1),f(v2),f(c)
print(len(E1),len(E2),len(E1&E2),len(C))
print('cand in1',len(C&E1),'in2',len(C&E2),'none',len(C-E1-E2))
print('E1 only',len(E1-E2),'E2 only',len(E2-E1))
for E,n in[(E1,'1'),(E2,'2')]:
    G=nx.Graph([tuple(e) for e in E]);print(n,G.number_of_nodes(),nx.transitivity(G),nx.average_clustering(G))
    deg=np.array([d for _,d in G.degree()]);print(deg.mean(),deg.max(),np.percentile(deg,[10,50,90]))
