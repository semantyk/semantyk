import pandas as pd, networkx as nx, numpy as np, random
def load(f):
    d=pd.read_csv(f); return [frozenset(x) for x in zip(d.u,d.v)]
E1=set(load('vista_1.csv'));E2=set(load('vista_2.csv'));Cl=load('candidatos.csv');C=set(Cl)
nodes=sorted(set().union(*E1,*E2,*C))
H=nx.Graph();H.add_nodes_from(nodes);H.add_edges_from(map(tuple,E1|E2))
G1=nx.Graph();G1.add_nodes_from(nodes);G1.add_edges_from(map(tuple,E1))
B=nx.Graph();B.add_nodes_from(nodes);B.add_edges_from(map(tuple,E1&E2))
def feats(e):
    u,v=tuple(e); out=[]
    for G in (H,G1,B):
        had=G.has_edge(u,v)
        if had: G.remove_edge(u,v)
        Nu=set(G[u]);Nv=set(G[v]);cn=Nu&Nv
        out+= [len(cn), len(cn)/max(1,len(Nu|Nv)), sum(1/np.log(G.degree(w)) for w in cn if G.degree(w)>1), G.degree(u)+G.degree(v), min(G.degree(u),G.degree(v))]
        if had: G.add_edge(u,v)
    return out
groups={'both':list(E1&E2),'E1only':list(E1-E2),'E2only':list(E2-E1),'neither':list(C-E1-E2)}
random.seed(0)
rnd=[]
while len(rnd)<1500:
    a,b=random.sample(nodes,2);e=frozenset((a,b))
    if e not in E1 and e not in E2 and e not in C: rnd.append(e)
groups['random']=rnd
import pickle
F={k:np.array([feats(e) for e in v]) for k,v in groups.items()}
pickle.dump((groups,F),open('F.pkl','wb'))
names=['cnH','jH','aaH','dsH','dminH','cn1','j1','aa1','ds1','dmin1','cnB','jB','aaB','dsB','dminB']
for k,X in F.items():
    print(k,len(X),' '.join(f'{n}={X[:,i].mean():.2f}' for i,n in enumerate(names)))
