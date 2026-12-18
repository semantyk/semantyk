exec(open('feats.py').read())
G1=nx.from_numpy_array(A1); G2=nx.from_numpy_array(A2); GB=nx.from_numpy_array(B)
for n,G in [('G1',G1),('G2',G2),('B',GB)]:
    cs=nx.community.louvain_communities(G,seed=1)
    print(n,len(cs),sorted([len(c) for c in cs],reverse=True)[:15],'Q=%.3f'%nx.community.modularity(G,cs))
# eigen spectrum of A1
w=np.linalg.eigvalsh(A1); print('A1 top eig',np.round(w[-10:],2),'bottom',np.round(w[:5],2))
w=np.linalg.eigvalsh(A2); print('A2 top eig',np.round(w[-10:],2),'bottom',np.round(w[:5],2))
