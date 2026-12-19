import pickle,random,numpy as np,pandas as pd,networkx as nx
groups,F=pickle.load(open('F.pkl','rb'))
def load(f):
    d=pd.read_csv(f); return [frozenset(x) for x in zip(d.u,d.v)]
E1=set(load('vista_1.csv'));E2=set(load('vista_2.csv'));C=set(load('candidatos.csv'))
nodes=sorted(set().union(*E1,*E2))
H=nx.Graph();H.add_edges_from(map(tuple,E1|E2))
rng=random.Random(5);r2=[]
while len(r2)<1500:
    a,b=rng.sample(nodes,2);e=frozenset((a,b))
    if e in E1 or e in E2 or e in C: continue
    if len(set(H[a])&set(H[b]))>=2: r2.append(e)
groups['rand2']=r2
pickle.dump((groups,F),open('F.pkl','wb'))
