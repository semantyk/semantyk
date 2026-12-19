exec(open('feats.py').read())
U=np.maximum(A1,A2); CN=U@U
M=np.triu(np.ones((N,N)),1).astype(bool) & (U==0)
print('pairs cnu>=2 not in views',(M&(CN>=2)).sum(), 'cnu>=3',(M&(CN>=3)).sum())
