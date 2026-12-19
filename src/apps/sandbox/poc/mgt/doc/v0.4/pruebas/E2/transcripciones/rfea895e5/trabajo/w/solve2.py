import sys, json, numpy as np, pandas as pd, scipy.ndimage as nd
from pysat.formula import IDPool
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical153
from scipy.spatial import Delaunay
D='/tmp/e2/rfea895e5/'
R=pd.read_csv(D+'filas.csv')['suma'].values
C=pd.read_csv(D+'columnas.csv')['suma'].values
Dg=dict(zip(*pd.read_csv(D+'diagonales.csv').values.T))
N=28; pool=IDPool(); cl=[]
x=lambda i,j: pool.id(('x',i,j))
for i in range(N):
  for j in range(N): x(i,j)
def eq(l,k): cl.extend(CardEnc.equals(lits=l,bound=k,vpool=pool,encoding=EncType.totalizer).clauses)
for i in range(N): eq([x(i,j) for j in range(N)],int(R[i]))
for j in range(N): eq([x(i,j) for i in range(N)],int(C[j]))
for k in range(-27,28): eq([x(i,i-k) for i in range(N) if 0<=i-k<N],int(Dg[k]))
for i in range(N-1):
  for j in range(N-1):
    a,b,c,d=x(i,j),x(i,j+1),x(i+1,j),x(i+1,j+1)
    cl.append([-a,-d,b,c]); cl.append([-b,-c,a,d])
s=Cadical153(bootstrap_with=cl)
st8=np.ones((3,3)); st4=nd.generate_binary_structure(2,1)
def convex_ok(cells):
    P=np.array(cells,float)
    try: h=Delaunay(P)
    except Exception: return True
    S=set(map(tuple,cells)); i0,j0=P.min(0).astype(int); i1,j1=P.max(0).astype(int)
    for i in range(i0,i1+1):
      for j in range(j0,j1+1):
        if (i,j) not in S and h.find_simplex([i,j],tol=1e-9)>=0: return False
    return True
sols=[]; it=0; cuts=0
while s.solve():
  it+=1
  m=set(v for v in s.get_model() if v>0)
  I=np.array([[1 if x(i,j) in m else 0 for j in range(N)] for i in range(N)])
  lab,n=nd.label(I,st8); bad=False
  for c in range(1,n+1):
    M=lab==c; cells=list(zip(*np.where(M)))
    _,n4=nd.label(M,st4)
    if n4!=1 or len(cells)<12 or not convex_ok(cells):
      ring=nd.binary_dilation(M,st8)&~M
      s.add_clause([-x(i,j) for i,j in cells]+[x(i,j) for i,j in zip(*np.where(ring))]); bad=True; cuts+=1
  if bad: continue
  if n!=4:
    s.add_clause([-x(i,j) if I[i,j] else x(i,j) for i in range(N) for j in range(N)]); continue
  sols.append(I); print('sol',len(sols),'it',it,'cuts',cuts); print('\n'.join(''.join(map(str,r)) for r in I),flush=True)
  json.dump([[''.join(map(str,r)) for r in J] for J in sols],open(D+'w/sols2.json','w'))
  if len(sols)>=5: break
  s.add_clause([-x(i,j) if I[i,j] else x(i,j) for i in range(N) for j in range(N)])
  if it%200==0: print('it',it,'cuts',cuts,flush=True)
print('total',len(sols),'it',it,flush=True)
