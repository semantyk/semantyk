exec(open('feats.py').read())
import pickle
P=pickle.load(open('pairs.pkl','rb'))
rng=np.random.default_rng(11)
iu=np.array(np.nonzero(np.triu(A1))).T
io=np.array(np.nonzero(np.triu(O2))).T
fal=np.array([[idx[x] for x in sorted(e)] for e in P['fal']])
f1=rng.integers(0,5,len(iu)); f2=rng.integers(0,5,len(io)); f3=rng.integers(0,5,len(fal))
R_r=np.zeros(len(iu)); R_o=np.zeros(len(io)); R_f=np.zeros(len(fal)); S=3
for k in range(5):
    H=nx.Graph(); H.add_nodes_from(range(N))
    tr=iu[f1!=k]
    H.add_weighted_edges_from([(a,b,1.0) for a,b in tr])
    H.add_weighted_edges_from([(a,b,0.4) for a,b in io[f2!=k]])
    for s in range(S):
        cs=nx.community.louvain_communities(H,seed=200*k+s); l=np.zeros(N,int)
        for j,c in enumerate(cs):
            for i in c: l[i]=j
        K=l.max()+1; sz=np.bincount(l,minlength=K)
        E=np.zeros((K,K)); np.add.at(E,(l[tr[:,0]],l[tr[:,1]]),1); E=E+E.T-np.diag(np.diag(E))
        npair=np.outer(sz,sz)-np.diag(sz); npair=np.where(np.eye(K,dtype=bool),sz*(sz-1)/2,npair)
        rate=(E+0.5)/(npair+5)
        g=lambda X: np.log(rate[l[X[:,0]],l[X[:,1]]])
        m=f1==k; R_r[m]+=g(iu[m])/S
        m=f2==k; R_o[m]+=g(io[m])/S
        m=f3==k; R_f[m]+=g(fal[m])/S
keyr={frozenset((nodes[a],nodes[b])):c for (a,b),c in zip(iu,R_r)}
keyo={frozenset((nodes[a],nodes[b])):c for (a,b),c in zip(io,R_o)}
np.savez('rate.npz',Rr=np.array([keyr[e] for e in P['ref']]),Ro=np.array([keyo[e] for e in P['v2o']]),Rf=R_f)
for nm,x in [('ref',np.array(list(keyr.values()))),('v2o',R_o),('fal',R_f)]:
    print(nm,np.round(np.percentile(x,[10,25,50,75,90]),2))
