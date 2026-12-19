import pandas as pd, networkx as nx, itertools, collections
v1=pd.read_csv('vista_1.csv'); v2=pd.read_csv('vista_2.csv')
f=lambda d:set(frozenset(x) for x in zip(d.u,d.v))
E1,E2=f(v1),f(v2)
t={}
for e in E1|E2: t[e]='B' if (e in E1 and e in E2) else ('1' if e in E1 else '2')
G=nx.Graph([tuple(e) for e in E1|E2])
cnt=collections.Counter()
for a in G:
    for b,c in itertools.combinations(G[a],2):
        if a<b<c or True:
            pass
for tri in (c for c in nx.enumerate_all_cliques(G) if len(c)==3):
    a,b,c=tri; cnt[''.join(sorted(t[frozenset(x)] for x in [(a,b),(b,c),(a,c)]))]+=1
print(cnt)
B=cnt['BBB']; print('BB1/BBB',cnt['1BB']/B,'BB2/BBB',cnt['2BB']/B, '-> r1 est', 1/(1+cnt['2BB']/B))
