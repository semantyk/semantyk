import pickle,numpy as np, networkx as nx, pandas as pd, random
def load(f):
    d=pd.read_csv(f); return [frozenset(x) for x in zip(d.u,d.v)]
groups,_=pickle.load(open('F.pkl','rb'))
E1=set(load('vista_1.csv'));E2=set(load('vista_2.csv'))
nodes=sorted(set().union(*E1,*E2));idx={n:i for i,n in enumerate(nodes)}
K=5;rng=random.Random(3)
fold={e:rng.randrange(K) for k in groups for e in groups[k]}
def emb(A,k=12):
    d=A.sum(1)+1;Dm=1/np.sqrt(d);L=Dm[:,None]*A*Dm[None,:]
    w,V=np.linalg.eigh(L);V=V[:,-k:];return V/ (np.linalg.norm(V,axis=1,keepdims=True)+1e-9)
X={k:[None]*len(v) for k,v in groups.items()}
for f in range(K):
    out=[]
    Gs=[]
    for base in (E1, E1|E2):
        G=nx.Graph();G.add_nodes_from(nodes);G.add_edges_from(tuple(e) for e in base if fold.get(e,-1)!=f)
        A=nx.to_numpy_array(G,nodelist=nodes);V=emb(A);P2=A@A;P3=P2@A
        coms=[{n:i for i,c in enumerate(nx.community.louvain_communities(G,seed=s)) for n in c} for s in (1,2,3)]
        deg=A.sum(1)
        Gs.append((G,A,V,P2,P3,coms,deg))
    for k,es in groups.items():
        for t,e in enumerate(es):
            if fold[e]!=f: continue
            u,v=tuple(e);i,j=idx[u],idx[v];row=[]
            for (G,A,V,P2,P3,coms,deg) in Gs:
                cn=P2[i,j];w=A[i]*A[j];aa=(w/np.log(np.maximum(deg,2))).sum();ra=(w/np.maximum(deg,1)).sum()
                row+=[np.log1p(cn),aa,ra,cn/max(1,deg[i]+deg[j]-cn),np.log1p(P3[i,j]),V[i]@V[j],np.mean([c[u]==c[v] for c in coms]),np.log1p(deg[i]+deg[j]),np.log1p(min(deg[i],deg[j]))]
            X[k][t]=row
X={k:np.array(v) for k,v in X.items()}
pickle.dump(X,open('Xcf.pkl','wb'))
nm='cn aa ra jac p3 cos com ds dmin'.split()
for k in X: print(k,' '.join(f'{a}={b:.2f}' for a,b in zip(nm+[n+'H' for n in nm],X[k].mean(0))))
