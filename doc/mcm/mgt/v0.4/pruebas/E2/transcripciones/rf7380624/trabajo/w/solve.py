import sys, json, itertools
import numpy as np
from pysat.formula import IDPool, CNF
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical153
D='/tmp/e2/rf7380624/'
def rd(f):
    L=open(D+f).read().split()[1:]
    return {int(a):int(b) for a,b in (l.split(',') for l in L)}
R=rd('filas.csv'); C=rd('columnas.csv'); K=rd('diagonales.csv')
N=28; O=4
pool=IDPool(); cnf=CNF()
P=[(i,j) for i in range(N) for j in range(N) if R[i]>0 and C[j]>0 and K[i-j]>0]
Ps=set(P)
x={(o,p):pool.id(('x',o,p)) for o in range(O) for p in P}
y={p:pool.id(('y',p)) for p in P}
for p in P:
    cnf.append([-y[p]]+[x[o,p] for o in range(O)])
    for o in range(O): cnf.append([-x[o,p],y[p]])
    for o1,o2 in itertools.combinations(range(O),2): cnf.append([-x[o1,p],-x[o2,p]])
def card(lits,k):
    if not lits:
        assert k==0; return
    e=CardEnc.equals(lits=lits,bound=k,vpool=pool,encoding=EncType.seqcounter)
    cnf.extend(e.clauses)
for i in range(N): card([y[p] for p in P if p[0]==i],R[i])
for j in range(N): card([y[p] for p in P if p[1]==j],C[j])
for k in range(-27,28): card([y[p] for p in P if p[0]-p[1]==k],K[k])
# non-touching
for p in P:
    for di in (-1,0,1):
        for dj in (-1,0,1):
            q=(p[0]+di,p[1]+dj)
            if q in Ps and q>p:
                for o1 in range(O):
                    for o2 in range(O):
                        if o1!=o2: cnf.append([-x[o1,p],-x[o2,q]])
# lines
lines=[]
for i in range(N): lines.append([(i,j) for j in range(N)])
for j in range(N): lines.append([(i,j) for i in range(N)])
for k in range(-27,28): lines.append([(i,i-k) for i in range(N) if 0<=i-k<N])
for s in range(55): lines.append([(i,s-i) for i in range(N) if 0<=s-i<N])
for (a,b) in [(1,2),(2,1),(1,-2),(2,-1),(1,3),(3,1),(1,-3),(3,-1)]:
    groups={}
    for i in range(N):
        for j in range(N):
            inv=b*i-a*j
            groups.setdefault(inv,[]).append((i,j))
    for inv,g in groups.items():
        g.sort()
        if len(g)>=3: lines.append(g)
cnt=0
for L in lines:
    L=[p for p in L]  # keep geometry; pixels not in Ps are 0
    n=len(L)
    for o in range(O):
        sv=[pool.id(('s',o,cnt,t)) for t in range(n)]
        ev=[pool.id(('e',o,cnt,t)) for t in range(n)]
        for t,p in enumerate(L):
            if p in Ps:
                cnf.append([-x[o,p],sv[t]]); cnf.append([-x[o,p],ev[t]])
            if t>0: cnf.append([-sv[t-1],sv[t]])
            if t<n-1: cnf.append([-ev[t+1],ev[t]])
        for t in range(1,n-1):
            p=L[t]
            cl=[-sv[t-1],-ev[t+1]]
            if p in Ps: cl.append(x[o,p])
            cnf.append(cl)
        cnt+=1
# size >=12 per object
for o in range(O):
    e=CardEnc.atleast(lits=[x[o,p] for p in P],bound=12,vpool=pool,encoding=EncType.seqcounter)
    cnf.extend(e.clauses)
PO=sorted(P)
for o in range(O):
    pr=[pool.id(('pre',o,t)) for t in range(len(PO))]
    for t,p in enumerate(PO):
        cnf.append([-x[o,p],pr[t]])
        if t>0: cnf.append([-pr[t-1],pr[t]]); cnf.append([-pr[t],pr[t-1],x[o,p]])
        else: cnf.append([-pr[t],x[o,p]])
    if o>0:
        prp=[pool.id(('pre',o-1,t)) for t in range(len(PO))]
        for t,p in enumerate(PO):
            cnf.append([-x[o,p]]+([prp[t-1]] if t>0 else []))
# symmetry: object order by first pixel (lexicographic). simple: object o's pixels, pixel p in o requires some object o'<o present at earlier pixel -> skip; use weaker: first pixel of P in order must be obj0 if on
print('vars',pool.top,'clauses',len(cnf.clauses),file=sys.stderr)
import networkx as nx
from scipy.spatial import ConvexHull
def comps(img):
    G=nx.Graph()
    on=[p for p in P if img[p]]
    G.add_nodes_from(on)
    for p in on:
        for q in ((p[0]+1,p[1]),(p[0],p[1]+1)):
            if q in img and img[q]: G.add_edge(p,q)
    return [list(c) for c in nx.connected_components(G)]
def dconvex(c):
    pts=np.array(c,float)
    if len(c)<3: return True
    try: h=ConvexHull(pts)
    except Exception: return True
    eq=h.equations
    i0,j0=pts.min(0).astype(int); i1,j1=pts.max(0).astype(int)
    S=set(map(tuple,c))
    for i in range(i0,i1+1):
        for j in range(j0,j1+1):
            if np.all(eq[:,:2]@[i,j]+eq[:,2]<=1e-9) and (i,j) not in S: return False
    return True
sols=[]
with Cadical153(bootstrap_with=cnf.clauses) as s:
    it=0
    while s.solve():
        m=set(l for l in s.get_model() if l>0)
        img={p:(y[p] in m) for p in P}
        cs=comps(img)
        ok=len(cs)==4 and all(len(c)>=12 and dconvex(c) for c in cs)
        it+=1
        if ok:
            sols.append(img); print('sol',it,file=sys.stderr,flush=True)
            rows=[''.join('1' if img.get((i,j),False) else '0' for j in range(N)) for i in range(N)]
            open('sol%d.json'%len(sols),'w').write(json.dumps(rows)); print('\n'.join(rows),file=sys.stderr,flush=True)
        print('it',it,ok,len(cs),file=sys.stderr,flush=True)
        s.add_clause([-y[p] if img[p] else y[p] for p in P])
        if it>=int(sys.argv[1]) or len(sols)>=5: break
    print('iters',it,'valid',len(sols),file=sys.stderr)
for img in sols:
    rows=[''.join('1' if (i,j) in img and img[(i,j)] else '0' for j in range(N)) for i in range(N)]
    print(json.dumps(rows))
