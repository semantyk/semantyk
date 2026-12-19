import pandas as pd, networkx as nx, json
G=nx.Graph(); G.add_nodes_from(range(250))
for f in ['aristas.csv','distintos.csv']:
    d=pd.read_csv(f); G.add_edges_from(zip(d.u,d.v))
print(G.number_of_edges())
# first fit
c={}
for i in range(250):
    used={c[j] for j in G[i] if j in c}; k=0
    while k in used:k+=1
    c[i]=k
print('base',max(c.values())+1)
ds=nx.coloring.greedy_color(G,'DSATUR'); print('dsatur',max(ds.values())+1)
cl=max(nx.find_cliques(G),key=len); print('clique',len(cl))
degs=sorted(d for _,d in G.degree()); print('maxdeg',degs[-1])
nx.write_edgelist(G,'w/g.txt',data=False)
json.dump(cl,open('w/clique.json','w'))
