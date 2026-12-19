import csv,sys,itertools,json
from pysat.solvers import Cadical153
from pysat.card import CardEnc,EncType
from pysat.formula import IDPool
D='/tmp/e2/re9a05fad/'
R={int(a):int(b) for a,b in list(csv.reader(open(D+'filas.csv')))[1:]}
C={int(a):int(b) for a,b in list(csv.reader(open(D+'columnas.csv')))[1:]}
G={int(a):int(b) for a,b in list(csv.reader(open(D+'diagonales.csv')))[1:]}
N=28;K=4
cells=[(i,j) for i in range(N) for j in range(N) if R[i]>0 and C[j]>0 and G[i-j]>0]
cs=set(cells)
pool=IDPool();cl=[]
x=lambda o,i,j: pool.id(('x',o,i,j))
y=lambda i,j: pool.id(('y',i,j))
for (i,j) in cells:
    cl.append([-y(i,j)]+[x(o,i,j) for o in range(K)])
    for o in range(K): cl.append([-x(o,i,j),y(i,j)])
    for a,b in itertools.combinations(range(K),2): cl.append([-x(a,i,j),-x(b,i,j)])
def card(lits,k):
    global cl
    if not lits:
        assert k==0;return
    e=CardEnc.equals(lits=lits,bound=k,vpool=pool,encoding=EncType.seqcounter)
    cl+=e.clauses
for i in range(N): card([y(i,j) for j in range(N) if (i,j) in cs],R[i])
for j in range(N): card([y(i,j) for i in range(N) if (i,j) in cs],C[j])
for k in range(-27,28): card([y(i,j) for (i,j) in cells if i-j==k],G[k])
# non touching
for (i,j) in cells:
    for di in (-1,0,1):
        for dj in (-1,0,1):
            if (di,dj)<=(0,0): continue
            q=(i+di,j+dj)
            if q in cs:
                for a in range(K):
                    for b in range(K):
                        if a!=b: cl.append([-x(a,i,j),-x(b,*q)])
# contiguity along lines
dirs=[(0,1),(1,0),(1,1),(1,-1),(1,2),(2,1),(1,-2),(2,-1),(1,3),(3,1),(1,-3),(3,-1),(2,3),(3,2),(2,-3),(3,-2)]
cnt=0
for (di,dj) in dirs:
    starts=set()
    for i in range(N):
        for j in range(N):
            if not (0<=i-di<N and 0<=j-dj<N): starts.add((i,j))
    for (i,j) in starts:
        line=[];a,b=i,j
        while 0<=a<N and 0<=b<N:
            line.append((a,b));a+=di;b+=dj
        # pts in cs; outside cs are zeros
        idx=[t for t,p in enumerate(line) if p in cs]
        if len(idx)<3: continue
        lo,hi=idx[0],idx[-1]
        seg=line[lo:hi+1]
        for o in range(K):
            L=[pool.id(('L',o,di,dj,p)) for p in seg]
            Rr=[pool.id(('R',o,di,dj,p)) for p in seg]
            xs=[x(o,*p) if p in cs else None for p in seg]
            n=len(seg)
            for t in range(n):
                # L[t] = some x before t (exclusive)
                if t==0: cl.append([-L[0]])
                else:
                    if xs[t-1]: cl.append([-xs[t-1],L[t]])
                    cl.append([-L[t-1],L[t]])
                if t==n-1: cl.append([-Rr[t]])
                else:
                    if xs[t+1]: cl.append([-xs[t+1],Rr[t]])
                    cl.append([-Rr[t+1],Rr[t]])
                if xs[t]: cl.append([-L[t],-Rr[t],xs[t]])
                else: cl.append([-L[t],-Rr[t]])
# each object size>=12
for o in range(K):
    e=CardEnc.atleast(lits=[x(o,i,j) for (i,j) in cells],bound=12,vpool=pool,encoding=EncType.seqcounter); cl+=e.clauses
# symmetry: object o's first cell ordering -- skip; instead project solutions on y
s=Cadical153(bootstrap_with=cl)
sols=[]
import time;t0=time.time()
while s.solve() and len(sols)<int(sys.argv[1]) and time.time()-t0<150:
    m=set(v for v in s.get_model() if v>0)
    img=[''.join('1' if (i,j) in cs and y(i,j) in m else '0' for j in range(N)) for i in range(N)]
    sols.append(img)
    s.add_clause([-y(i,j) if y(i,j) in m else y(i,j) for (i,j) in cells])
print(len(sols),time.time()-t0)
json.dump(sols,open(D+'s/sols.json','w'))
for r in sols[0]: print(r)
