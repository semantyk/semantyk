exec(open('feats.py').read())
import random
rng=np.random.default_rng(0); random.seed(0)
G1=nx.from_numpy_array(A1)
# held-out within fraction
E1l=[tuple(sorted(np.nonzero(np.triu(A1))[0][i:i+1]))for i in []]
iu=np.array(np.nonzero(np.triu(A1))).T
r=[]
for s in range(3):
    m=rng.random(len(iu))<0.2
    H=nx.Graph(); H.add_nodes_from(range(N)); H.add_edges_from(map(tuple,iu[~m]))
    cs=nx.community.louvain_communities(H,seed=s); l=np.zeros(N,int)
    for k,c in enumerate(cs):
        for i in c: l[i]=k
    r.append((l[iu[m,0]]==l[iu[m,1]]).mean())
print('held-out within true',np.round(r,3))
lab=np.load('lab.npy')
vol=np.bincount(lab[lab>=0],weights=d2[lab>=0])
print('deg-weighted random within',(vol**2).sum()/vol.sum()**2)
