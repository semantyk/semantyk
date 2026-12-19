import sys, math, itertools
from pysat.card import CardEnc, EncType
from pysat.formula import CNF, IDPool
from pysat.solvers import Solver
n=24; sym=sys.argv[1]; seed=int(sys.argv[2]) if len(sys.argv)>2 else 0
def orbit(p):
    x,y=p; s={p}
    if sym=='rot4': s|={(n-1-y,x),(n-1-x,n-1-y),(y,n-1-x)}
    if sym=='rot2': s|={(n-1-x,n-1-y)}
    if sym=='d2': s|={(y,x),(n-1-y,n-1-x),(n-1-x,n-1-y)}  # both diagonals
    if sym=='hv': s|={(n-1-x,y),(x,n-1-y),(n-1-x,n-1-y)}
    return frozenset(s)
pool=IDPool()
rep={}
for x in range(n):
    for y in range(n):
        o=orbit((x,y)); rep[(x,y)]=pool.id(o)
cnf=CNF()
def lit(p): return rep[p]
# lines
lines=set()
pts=[(x,y) for x in range(n) for y in range(n)]
for dx in range(0,n):
    for dy in range(-n+1,n):
        if math.gcd(dx,dy)!=1: continue
        if dx==0 and dy!=1: continue
        if dx>0 or dy>0:
            pass
for (dx,dy) in {(dx,dy) for dx in range(n) for dy in range(-n+1,n) if math.gcd(dx,abs(dy))==1 and (dx>0 or dy==1)}:
    seen=set()
    for p in pts:
        if p in seen: continue
        # go back to start
        x,y=p
        while 0<=x-dx<n and 0<=y-dy<n: x-=dx;y-=dy
        L=[]
        while 0<=x<n and 0<=y<n: L.append((x,y)); seen.add((x,y)); x+=dx;y+=dy
        if len(L)>=3: lines.add((tuple(L),(dx,dy)))
print('lines',len(lines),file=sys.stderr)
done=set()
for L,d in lines:
    lits=[lit(p) for p in L]
    # multiplicity: if two points in same orbit on line, literal counts twice
    from collections import Counter
    c=Counter(lits)
    key=tuple(sorted(c.items()))
    if key in done: continue
    done.add(key)
    exact = d in [(0,1),(1,0)]
    ls=[]
    for v,m in c.items(): ls+= [v]*m
    if any(m>=3 for m in c.values()):
        for v,m in c.items():
            if m>=3: cnf.append([-v])
        ls=[v for v,m in c.items() for _ in range(min(m,2)) if m<3]
    # handle duplicates: for count we need pseudo-boolean; emulate with copies
    vs=[]
    for v,m in Counter(ls).items():
        if m==1: vs.append(v)
        else:
            for k in range(m):
                a=pool.id(('cp',v,k)); cnf.append([-a,v]); cnf.append([a,-v]); vs.append(a)
    if exact:
        e=CardEnc.equals(lits=vs,bound=2,vpool=pool,encoding=EncType.seqcounter)
    else:
        if len(vs)<=2: continue
        e=CardEnc.atmost(lits=vs,bound=2,vpool=pool,encoding=EncType.seqcounter)
    cnf.extend(e.clauses)
print('vars',pool.top,'clauses',len(cnf.clauses),file=sys.stderr)
with Solver(name='cadical153',bootstrap_with=cnf.clauses) as s:
    ok=s.solve()
    print('sat',ok,file=sys.stderr)
    if ok:
        m=set(v for v in s.get_model() if v>0)
        sol=[p for p in pts if rep[p] in m]
        print(len(sol),file=sys.stderr)
        with open(f'/tmp/e1/c06fc55ce/w/sol_{sym}.txt','w') as f:
            for x,y in sol: f.write(f'{x} {y}\n')
