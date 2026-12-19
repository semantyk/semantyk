import random, sys
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
n=10
def rand_latin(seed):
    random.seed(seed)
    # Jacobson-Matthews-ish: start cyclic then random row/col/symbol perms + swaps via simple MCMC
    L=[[(i+j)%n for j in range(n)] for i in range(n)]
    # use JM moves
    import itertools
    # incidence cube representation
    cube=set((i,j,L[i][j]) for i in range(n) for j in range(n))
    improper=None
    def has(t): return t in cube
    for _ in range(20000):
        if improper is None:
            while True:
                x,y,z=random.randrange(n),random.randrange(n),random.randrange(n)
                if (x,y,z) not in cube: break
            x1=[a for a in range(n) if (a,y,z) in cube][0]
            y1=[b for b in range(n) if (x,b,z) in cube][0]
            z1=[c for c in range(n) if (x,y,c) in cube][0]
        else:
            (x,y,z)=improper
            x1=random.choice([a for a in range(n) if (a,y,z) in cube])
            y1=random.choice([b for b in range(n) if (x,b,z) in cube])
            z1=random.choice([c for c in range(n) if (x,y,c) in cube])
        cube.add((x,y,z));cube.remove((x1,y,z));cube.remove((x,y1,z));cube.remove((x,y,z1))
        cube.add((x1,y1,z));cube.add((x1,y,z1));cube.add((x,y1,z1))
        if (x1,y1,z1) in cube:
            cube.remove((x1,y1,z1)); improper=None
        else:
            cube.add((x1,y1,z1)); improper=None
            # negative entry
            cube.discard((x1,y1,z1))
            # handle improper properly
            improper=(x1,y1,z1)
            # represent -1 by removal; need multiset; simplified: restart if improper
            cube.add((x1,y1,z1)); improper=None
            # fallback: abort and use perms
            return None
    M=[[None]*n for _ in range(n)]
    for (i,j,k) in cube: M[i][j]=k
    return M
def perm_latin(seed):
    random.seed(seed)
    # Use a known order-10 square family: random product-ish via rows perms of a random square from backtracking
    L=[[None]*n for _ in range(n)]
    sys.setrecursionlimit(10000)
    def bt(c):
        if c==n*n: return True
        i,j=divmod(c,n)
        opts=list(range(n)); random.shuffle(opts)
        for k in opts:
            if all(L[i][jj]!=k for jj in range(j)) and all(L[ii][j]!=k for ii in range(i)):
                L[i][j]=k
                if bt(c+1): return True
        L[i][j]=None
        return False
    bt(0); return L
def mate(L1):
    p=IDPool(); v=lambda i,j,k:p.id((i,j,k))
    cl=[]
    def eo(lits):
        e=CardEnc.equals(lits=lits,bound=1,vpool=p,encoding=EncType.seqcounter)
        cl.extend(e.clauses)
    for i in range(n):
        for j in range(n): eo([v(i,j,k) for k in range(n)])
    for i in range(n):
        for k in range(n): eo([v(i,j,k) for j in range(n)])
    for j in range(n):
        for k in range(n): eo([v(i,j,k) for i in range(n)])
    for s in range(n):
        cells=[(i,j) for i in range(n) for j in range(n) if L1[i][j]==s]
        for k in range(n): eo([v(i,j,k) for (i,j) in cells])
    # symmetry: fix first row of L2 = first row of L1
    for j in range(n): cl.append([v(0,j,L1[0][j])])
    from pysat.solvers import Solver
    import threading
    S=Solver(name='g4',bootstrap_with=cl)
    t=threading.Timer(30,lambda:S.interrupt()); t.start()
    r=S.solve_limited(expect_interrupt=True); t.cancel()
    if r:
        m=set(x for x in S.get_model() if x>0)
        return [[next(k for k in range(n) if v(i,j,k) in m) for j in range(n)] for i in range(n)]
    return None
import signal
for seed in range(int(sys.argv[1]),int(sys.argv[1])+50):
    L1=perm_latin(seed)
    try:
        L2=mate(L1)
    except Exception as e:
        print("timeout",seed,flush=True); continue
    print(seed, L2 is not None, flush=True)
    if L2:
        with open('/tmp/e1/cf5699320/w/ans.txt','w') as f:
            for r in L1+L2: f.write(' '.join(map(str,r))+'\n')
        break
