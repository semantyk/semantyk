import pickle,numpy as np, networkx as nx, pandas as pd, random,sys
def load(f):
    d=pd.read_csv(f); return [frozenset(x) for x in zip(d.u,d.v)]
groups,_=pickle.load(open('F.pkl','rb'))
s0,s1,q=pickle.load(open(sys.argv[1],'rb'))
E1=set(load('vista_1.csv'));E2=set(load('vista_2.csv'))
qmap={e:q[i] for i,e in enumerate(groups['E2only'])}
nodes=sorted(set().union(*E1,*E2));idx={n:i for i,n in enumerate(nodes)}
K=5;rng=random.Random(3)
fold={e:rng.randrange(K) for k in groups for e in groups[k]}
def emb(A,k=12):
    d=A.sum(1)+1;Dm=1/np.sqrt(d);L=Dm[:,None]*A*Dm[None,:]
    w,V=np.linalg.eigh(L);V=V[:,-k:];return V/ (np.linalg.norm(V,axis=1,keepdims=True)+1e-9)
X={k:[None]*len(v) for k,v in groups.items()}
for f in range(K):
    G=nx.Graph();G.add_nodes_from(nodes)
    for e in E1:
        if fold.get(e,-1)!=f: G.add_edge(*tuple(e),weight=1.0)
    for e,w in qmap.items():
        if fold.get(e,-1)!=f: G.add_edge(*tuple(e),weight=float(w))
    A=nx.to_numpy_array(G,nodelist=nodes,weight='weight');V=emb(A);P2=A@A;P3=P2@A;deg=A.sum(1)
    coms=[{n:i for i,c in enumerate(nx.community.louvain_communities(G,weight='weight',seed=s)) for n in c} for s in (1,2,3,4,5)]
    for k,es in groups.items():
        for t,e in enumerate(es):
            if fold[e]!=f: continue
            u,v=tuple(e);i,j=idx[u],idx[v]
            w=np.minimum(A[i],A[j])
            X[k][t]=[np.log1p(P2[i,j]),(A[i]*A[j]/np.log(np.maximum(deg,2)+1)).sum(),np.log1p(w.sum()),np.log1p(P3[i,j]),V[i]@V[j],np.mean([c[u]==c[v] for c in coms]),np.log1p(deg[i]+deg[j]),np.log1p(min(deg[i],deg[j]))]
X={k:np.array(v) for k,v in X.items()}
X0=pickle.load(open('Xcf.pkl','rb'))
XX={k:np.hstack([X0[k],X[k]]) for k in X}
pickle.dump(XX,open(sys.argv[2],'wb'))
for k in X: print(k,np.round(X[k].mean(0),2))
