exec(open('feats.py').read())
rng=np.random.default_rng(5)
iu=np.array(np.nonzero(np.triu(A1))).T
io=np.array(np.nonzero(np.triu(O2))).T
m=rng.random(len(iu))<0.2
p=d1/d1.sum()
fa=rng.choice(N,(6000,2),p=p); fa=fa[fa[:,0]!=fa[:,1]]
for w in [0,0.2,0.4,0.7]:
  for res in [0.7,1.0,1.5,2.0]:
    H=nx.Graph(); H.add_nodes_from(range(N))
    H.add_weighted_edges_from([(a,b,1.0) for a,b in iu[~m]])
    if w>0: H.add_weighted_edges_from([(a,b,w) for a,b in io])
    tws=[];fws=[]
    for s in range(2):
        cs=nx.community.louvain_communities(H,seed=s,resolution=res); l=np.zeros(N,int)
        for j,c in enumerate(cs):
            for i in c: l[i]=j
        tws.append((l[iu[m,0]]==l[iu[m,1]]).mean()); fws.append((l[fa[:,0]]==l[fa[:,1]]).mean())
    tw=np.mean(tws); fw=np.mean(fws)
    print(w,res,len(cs),'tw %.3f fw %.3f diff %.3f LR %.2f'%(tw,fw,tw-fw,tw/fw))
