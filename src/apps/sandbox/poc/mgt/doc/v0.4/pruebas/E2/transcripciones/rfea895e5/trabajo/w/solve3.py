import sys, itertools, json
import numpy as np, pandas as pd
from pysat.formula import IDPool, CNF
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical153
D='/tmp/e2/rfea895e5/'
R=pd.read_csv(D+'filas.csv')['suma'].values
C=pd.read_csv(D+'columnas.csv')['suma'].values
Dg=dict(zip(*pd.read_csv(D+'diagonales.csv').values.T))
N=28; K=int(sys.argv[1]) if len(sys.argv)>1 else 4
shape = len(sys.argv)>2 and sys.argv[2]=='shape'
pool=IDPool(); cl=[]
x=lambda i,j: pool.id(('x',i,j))
y=lambda o,i,j: pool.id(('y',o,i,j))
def eq(lits,k):
    cl.extend(CardEnc.equals(lits=lits,bound=k,vpool=pool,encoding=EncType.seqcounter).clauses)
for i in range(N): eq([x(i,j) for j in range(N)],int(R[i]))
for j in range(N): eq([x(i,j) for i in range(N)],int(C[j]))
for k in range(-27,28): eq([x(i,i-k) for i in range(N) if 0<=i-k<N],int(Dg[k]))
lines=[]
for i in range(N): lines.append([(i,j) for j in range(N)])
for j in range(N): lines.append([(i,j) for i in range(N)])
for k in range(-27,28): lines.append([(i,i-k) for i in range(N) if 0<=i-k<N])
for s in range(0,55): lines.append([(i,s-i) for i in range(N) if 0<=s-i<N])
if shape:
  for i in range(N):
    for j in range(N):
      ys=[y(o,i,j) for o in range(K)]
      cl.append([-x(i,j)]+ys)
      for v in ys: cl.append([-v,x(i,j)])
      cl.extend(CardEnc.atmost(lits=ys,bound=1,vpool=pool).clauses)
      for di,dj in [(0,1),(1,0),(1,1),(1,-1)]:
        a,b=i+di,j+dj
        if 0<=a<N and 0<=b<N:
          for o in range(K):
            for p in range(K):
              if o!=p: cl.append([-y(o,i,j),-y(p,a,b)])
  for o in range(K):
    cl.extend(CardEnc.atleast(lits=[y(o,i,j) for i in range(N) for j in range(N)],bound=12,vpool=pool,encoding=EncType.seqcounter).clauses)
    for L in lines:
      if len(L)<3: continue
      z=[pool.id(('z',o,id(L),t)) for t in range(len(L))]
      for t in range(len(L)-1):
        a=y(o,*L[t]); b=y(o,*L[t+1])
        cl.append([-a,b,z[t+1]]); cl.append([-z[t],z[t+1]])
      for t in range(len(L)): cl.append([-z[t],-y(o,*L[t])])
  order=[(i,j) for i in range(N) for j in range(N)]
  Pv=lambda o,t: pool.id(('P',o,t))
  for o in range(K):
    cl.append([-Pv(o,0)])
    for t,(i,j) in enumerate(order):
      cl.append([-Pv(o,t),Pv(o,t+1)]); cl.append([-y(o,i,j),Pv(o,t+1)])
      cl.append([-Pv(o,t+1),Pv(o,t),y(o,i,j)])
  for o in range(K-1):
    for t in range(len(order)):
      cl.append([-Pv(o+1,t+1),Pv(o,t)])
s=Cadical153(bootstrap_with=cl)
def img(m):
    S=set(v for v in m if v>0)
    return np.array([[1 if x(i,j) in S else 0 for j in range(N)] for i in range(N)]),S
def labels(S):
    L=np.full((N,N),-1)
    for o in range(K):
      for i in range(N):
        for j in range(N):
          if y(o,i,j) in S: L[i,j]=o
    return L
import scipy.ndimage as nd
def convex_ok(cells):
    from scipy.spatial import ConvexHull, Delaunay
    P=np.array(cells,float)
    try: h=Delaunay(P)
    except Exception: return True
    i0,j0=P.min(0).astype(int); i1,j1=P.max(0).astype(int)
    st=set(map(tuple,cells))
    for i in range(i0,i1+1):
      for j in range(j0,j1+1):
        if (i,j) not in st and h.find_simplex([i,j],tol=1e-9)>=0: return False
    return True
sols=[]
it=0
while s.solve():
    it+=1
    I,S=img(s.get_model())
    ok=True
    if shape:
      lab,n=nd.label(I,np.ones((3,3))); bad=False
      for c in range(1,n+1):
        M=lab==c; cells=list(zip(*np.where(M)))
        _,n4=nd.label(M)
        if n4!=1 or len(cells)<12 or not convex_ok(cells):
          ring=nd.binary_dilation(M,np.ones((3,3)))&~M
          s.add_clause([-x(i,j) for i,j in cells]+[x(i,j) for i,j in zip(*np.where(ring))]); bad=True
      if not bad and n!=4:
        s.add_clause([-x(i,j) if I[i,j] else x(i,j) for i in range(N) for j in range(N)]); bad=True
      if bad:
        if it%20==0: print('it',it,flush=True)
        continue
    sols.append(I)
    print('sol',len(sols),'iters',it); print('\n'.join(''.join(map(str,r)) for r in I)); sys.stdout.flush()
    if len(sols)>=3: break
    s.add_clause([-x(i,j) if I[i,j] else x(i,j) for i in range(N) for j in range(N)])
print('total',len(sols))
if sols: json.dump([[''.join(map(str,r)) for r in I] for I in sols],open(D+'w/sols3.json','w'))
