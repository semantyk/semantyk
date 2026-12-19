exec(open('feats.py').read())
import pickle
P=pickle.load(open('pairs.pkl','rb'))
rng=np.random.default_rng(7)
iu=np.array(np.nonzero(np.triu(A1))).T
io=np.array(np.nonzero(np.triu(O2))).T
fal=np.array([[idx[x] for x in sorted(e)] for e in P['fal']])
f1=rng.integers(0,5,len(iu)); f2=rng.integers(0,5,len(io))
co_r=np.zeros(len(iu)); co_o=np.zeros(len(io)); co_f=np.zeros(len(fal)); S=4
for k in range(5):
    H=nx.Graph(); H.add_nodes_from(range(N))
    H.add_weighted_edges_from([(a,b,1.0) for a,b in iu[f1!=k]])
    H.add_weighted_edges_from([(a,b,0.4) for a,b in io[f2!=k]])
    for s in range(S):
        cs=nx.community.louvain_communities(H,seed=100*k+s); l=np.zeros(N,int)
        for j,c in enumerate(cs):
            for i in c: l[i]=j
        mr=f1==k; co_r[mr]+=(l[iu[mr,0]]==l[iu[mr,1]])/S
        mo=f2==k; co_o[mo]+=(l[io[mo,0]]==l[io[mo,1]])/S
        co_f+=(l[fal[:,0]]==l[fal[:,1]])/(S*5)
# map to pair order
keyr={frozenset((nodes[a],nodes[b])):c for (a,b),c in zip(iu,co_r)}
keyo={frozenset((nodes[a],nodes[b])):c for (a,b),c in zip(io,co_o)}
Cr=np.array([keyr[e] for e in P['ref']]); Co=np.array([keyo[e] for e in P['v2o']])
np.savez('co.npz',Cr=Cr,Co=Co,Cf=co_f)
print('mean co ref',Cr.mean(),'v2o',Co.mean(),'fal',co_f.mean())
print('ref hist',np.histogram(Cr,[0,0.01,0.5,0.99,1.01])[0]/len(Cr))
print('fal hist',np.histogram(co_f,[0,0.01,0.5,0.99,1.01])[0]/len(co_f))
print('v2o hist',np.histogram(Co,[0,0.01,0.5,0.99,1.01])[0]/len(Co))
