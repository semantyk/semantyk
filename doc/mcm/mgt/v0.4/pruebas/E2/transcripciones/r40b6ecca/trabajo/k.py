import pandas as pd, numpy as np
from scipy.optimize import nnls
def load(f):
    d=pd.read_csv(f); return set(frozenset(x) for x in zip(d.u,d.v))
E1=load('vista_1.csv');E2=load('vista_2.csv');C=load('candidatos.csv')
nodes=sorted(set().union(*E1,*E2,*C)); idx={n:i for i,n in enumerate(nodes)}; N=len(nodes)
z=np.load('z.npy'); K=z.max()+1; sz=np.bincount(z)
def cnt(S):
    M=np.zeros((K,K))
    for e in S:
        a,b=sorted(z[idx[x]] for x in e); M[a,b]+=1
    return M
B=cnt(E1&E2);O1=cnt(E1-E2);O2=cnt(E2-E1);NN=cnt(C-E1-E2)
npairs=np.outer(sz,sz).astype(float); np.fill_diagonal(npairs,sz*(sz-1)/2)
iu=np.triu_indices(K); intra=iu[0]==iu[1]
b,o1,o2,n,nn=[M[iu] for M in (B,O1,O2,npairs,NN)]
p2=b.sum()/(b.sum()+o1.sum())
sol,_=nnls(np.column_stack([b,n]),o2); k,f=sol; p1=1/(1+k)
print('p2',p2,'p1',p1,'f',f)
rho=(b+o1)/p1/n
truE2=rho*n*(1-p1)*p2; fakeE2=o2-truE2
truN=rho*n*(1-p1)*(1-p2)
for i in range(len(b)):
    print(iu[0][i],iu[1][i],'intra' if intra[i] else '', 'rho %.3f'%rho[i],'o2 %d trueE2 %.1f (%.2f)'%(o2[i],truE2[i],truE2[i]/max(o2[i],1)),'none %d trueN %.1f (%.2f)'%(nn[i],truN[i],truN[i]/max(nn[i],1)))
print('intra o2',o2[intra].sum(),truE2[intra].sum(),'inter',o2[~intra].sum(),truE2[~intra].sum())
print('intra none',nn[intra].sum(),truN[intra].sum(),'inter',nn[~intra].sum(),truN[~intra].sum())
np.savez('blk.npz',rho=rho,iu0=iu[0],iu1=iu[1],p1=p1,p2=p2,f=f)
