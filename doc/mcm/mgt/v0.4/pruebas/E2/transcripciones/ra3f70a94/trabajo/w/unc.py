import sys; sys.path.insert(0,'/tmp/e2/ra3f70a94/w')
from fit import *
zx=pd.read_csv('/tmp/e2/ra3f70a94/zona_x.csv').t.values
R0=R0_of(Z); kE,kI=1,2
p=np.array([7.314,6.266,4.373,0.971])
f=lambda q:nll(q,kE,kI,R0,50.)
h=np.array([0.2,0.05,0.03,0.005]); n=4; H=np.zeros((n,n)); f0=f(p)
for i in range(n):
  for j in range(i,n):
    ei=np.eye(n)[i]*h[i]; ej=np.eye(n)[j]*h[j]
    H[i,j]=H[j,i]=(f(p+ei+ej)-f(p+ei-ej)-f(p-ei+ej)+f(p-ei-ej))/(4*h[i]*h[j])
C=np.linalg.inv(H); print(np.sqrt(np.diag(C)))
rng=np.random.default_rng(0); Y=[]
for s in range(40):
  q=rng.multivariate_normal(p,C); q[3]=min(max(q[3],0),1)
  Y.append(sim(q,kE,kI,R0)[1][zx])
Y=np.array(Y); np.save('/tmp/e2/ra3f70a94/w/Y.npy',Y)
print(np.round(Y.std(0)).astype(int)); print(np.round(Y.mean(0)).astype(int))
