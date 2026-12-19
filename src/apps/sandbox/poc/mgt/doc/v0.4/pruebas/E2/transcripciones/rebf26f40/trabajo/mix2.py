exec(open('feats.py').read())
rng=np.random.default_rng(1)
lab=np.load('lab.npy')
iu=np.array(np.nonzero(np.triu(A1))).T
B_set=set(map(frozenset,[(nodes[a],nodes[b]) for a,b in iu]))&E2
# within label for reference true edges via 5-fold holdout on G1
fold=rng.integers(0,5,len(iu)); wref={}
for k in range(5):
    H=nx.Graph(); H.add_nodes_from(range(N)); H.add_edges_from(map(tuple,iu[fold!=k]))
    cs=nx.community.louvain_communities(H,seed=k); l=np.zeros(N,int)
    for j,c in enumerate(cs):
        for i in c: l[i]=j
    for a,b in iu[fold==k]: wref[frozenset((nodes[a],nodes[b]))]=int(l[a]==l[b])
def within(pairs): return np.array([int(lab[idx[tuple(e)[0]]]==lab[idx[tuple(e)[1]]]) for e in pairs])
both=sorted(E1&E2,key=sorted); v1o=sorted(E1-E2,key=sorted); v2o=sorted(E2-E1,key=sorted); non=sorted(C-E1-E2,key=sorted)
ref=both+v1o
Xr=F(ref); Wr=np.array([wref[e] for e in ref])
Xo=F(v2o); Wo=within(v2o); Xn=F(non); Wn=within(non)
# false reference: degree-weighted random pairs
p=d1/d1.sum(); fal=set()
while len(fal)<8000:
    a,b=rng.choice(N,2,p=p)
    if a==b: continue
    e=frozenset((nodes[a],nodes[b]))
    if e in E1 or e in E2: continue
    fal.add(e)
fal=sorted(fal,key=sorted); Xf=F(fal); Wf=within(fal)
np.savez('mix.npz',Xr=Xr,Wr=Wr,Xo=Xo,Wo=Wo,Xn=Xn,Wn=Wn,Xf=Xf,Wf=Wf)
import pickle; pickle.dump(dict(v2o=v2o,non=non,v1o=v1o,fal=fal,ref=ref),open('pairs.pkl','wb'))
print('within ref',Wr.mean(),'fal',Wf.mean(),'v2o',Wo.mean(),'non',Wn.mean())
