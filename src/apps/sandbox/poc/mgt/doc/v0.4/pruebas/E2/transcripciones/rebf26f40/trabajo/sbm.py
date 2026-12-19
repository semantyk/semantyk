exec(open('feats.py').read())
GB=nx.from_numpy_array(A1)
best=None
for s in range(10):
    cs=nx.community.louvain_communities(GB,seed=s,resolution=1.0)
    Q=nx.community.modularity(GB,cs)
    if best is None or Q>best[0]: best=(Q,cs)
cs=[c for c in best[1]]
lab=np.full(N,-1)
for k,c in enumerate(sorted(cs,key=len,reverse=True)):
    for i in c: lab[i]=k
print('Q',best[0],[len(c) for c in sorted(cs,key=len,reverse=True)])
np.save('lab.npy',lab)
def same(pairs): return np.array([lab[idx[tuple(e)[0]]]==lab[idx[tuple(e)[1]]] for e in pairs])
for n,g in [('both',E1&E2),('v1o',E1-E2),('v2o',E2-E1),('none',C-E1-E2)]:
    s=same(g); print(n,len(g),'within %.3f'%s.mean(), s.sum())
sz=np.bincount(lab[lab>=0]); npw=(sz*(sz-1)/2).sum(); ntot=N*(N-1)/2
print('within pairs',npw,'between',ntot-npw)
