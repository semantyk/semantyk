import sys; sys.path.insert(0,'/tmp/e2/rb924c2ea/s')
from rcp import *
st=json.load(open(sys.argv[1]))['inicio']; assert len(st)==n and all(isinstance(x,int) and x>=0 for x in st)
for j in range(n):
    for i in pred[j]: assert st[j]>=st[i]+dur[i],(i,j)
M=ms(st); u=np.zeros((M,4),int)
for j in range(n): u[st[j]:st[j]+dur[j]]+=req[j]
assert (u<=cap).all(); print('ok',M)
