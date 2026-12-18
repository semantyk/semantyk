import csv,sys,itertools,json
from pysat.formula import IDPool,CNF
from pysat.card import CardEnc,EncType
from pysat.solvers import Cadical153
D='/tmp/e2/re8a4aacd/'
def rd(f): return {int(r[0]):int(r[1]) for r in list(csv.reader(open(D+f)))[1:]}
R,C,G=rd('filas.csv'),rd('columnas.csv'),rd('diagonales.csv')
N=28;K=4
pool=IDPool();cnf=[]
x=lambda i,j:pool.id(('x',i,j))
y=lambda i,j,k:pool.id(('y',i,j,k))
def card(lits,b,kind='eq'):
    if kind=='eq': e=CardEnc.equals(lits,b,vpool=pool,encoding=EncType.seqcounter)
    elif kind=='ge': e=CardEnc.atleast(lits,b,vpool=pool,encoding=EncType.seqcounter)
    cnf.extend(e.clauses)
for i in range(N): card([x(i,j) for j in range(N)],R[i])
for j in range(N): card([x(i,j) for i in range(N)],C[j])
for k in range(-27,28): card([x(i,i-k) for i in range(N) if 0<=i-k<N],G[k])
# zero forced
for i in range(N):
  for j in range(N):
    if R[i]==0 or C[j]==0 or G[i-j]==0: cnf.append([-x(i,j)])
for i in range(N):
  for j in range(N):
    ys=[y(i,j,k) for k in range(K)]
    cnf.append([-x(i,j)]+ys)
    for k in range(K): cnf.append([x(i,j),-ys[k]])
    for a,b in itertools.combinations(ys,2): cnf.append([-a,-b])
    for di in (0,1):
      for dj in (-1,0,1):
        if (di,dj) in [(0,0),(0,-1)]: continue
        i2,j2=i+di,j+dj
        if 0<=i2<N and 0<=j2<N:
          for k in range(K):
            for k2 in range(K):
              if k!=k2: cnf.append([-y(i,j,k),-y(i2,j2,k2)])
for k in range(K): card([y(i,j,k) for i in range(N) for j in range(N)],12,'ge')
# convexity along lines
dirs=[(0,1),(1,0),(1,1),(1,-1),(1,2),(2,1),(1,-2),(2,-1),(1,3),(3,1),(1,-3),(3,-1),(2,3),(3,2),(2,-3),(3,-2)]
def lines(d):
    di,dj=d;out=[]
    for i in range(N):
      for j in range(N):
        pi,pj=i-di,j-dj
        if 0<=pi<N and 0<=pj<N: continue
        L=[];a,b=i,j
        while 0<=a<N and 0<=b<N: L.append((a,b));a+=di;b+=dj
        if len(L)>=3: out.append(L)
    return out
for d in dirs:
  for L in lines(d):
    for k in range(K):
      v=[y(a,b,k) for a,b in L];n=len(v)
      p=[pool.id(('p',d,L[0],k,t)) for t in range(n)]
      q=[pool.id(('q',d,L[0],k,t)) for t in range(n)]
      # p[t] <-> exists s<=t ; only need p[t] -> implied: v[s]->p[t] for s<=t ; p chain
      for t in range(n):
        cnf.append([-v[t],p[t]]); cnf.append([-v[t],q[t]])
        if t>0: cnf.append([-p[t-1],p[t]])
        if t<n-1: cnf.append([-q[t+1],q[t]])
      for t in range(1,n-1):
        cnf.append([-p[t-1],v[t],-q[t+1]])
# symmetry: object order by first pixel: weak - skip
s=Cadical153(bootstrap_with=cnf)
import networkx as nx
sols=[]
while s.solve():
    m=set(l for l in s.get_model() if l>0)
    img=[[1 if x(i,j) in m else 0 for j in range(N)] for i in range(N)]
    sols.append(img)
    print('sol',len(sols),flush=True)
    for r in img: print(''.join(map(str,r)))
    s.add_clause([-x(i,j) if img[i][j] else x(i,j) for i in range(N) for j in range(N)])
    if len(sols)>=int(sys.argv[1]): break
json.dump(sols,open(D+'s/sols.json','w'))
print('total',len(sols))
