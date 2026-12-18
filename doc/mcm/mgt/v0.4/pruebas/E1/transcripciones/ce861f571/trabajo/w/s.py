import sys, math, itertools, random
from collections import defaultdict, Counter
from pysat.solvers import Minicard
n=24; sym=sys.argv[1]; seed=int(sys.argv[2]) if len(sys.argv)>2 else 0
pts=[(x,y) for x in range(n) for y in range(n)]
def orbit(p):
    x,y=p
    if sym=='rot90': return {(x,y),(y,n-1-x),(n-1-x,n-1-y),(n-1-y,x)}
    if sym=='rot180': return {(x,y),(n-1-x,n-1-y)}
    if sym=='rot180d': # 180 + diagonal reflection
        s={(x,y),(n-1-x,n-1-y)}; return s|{(b,a) for a,b in s}
    return {(x,y)}
oid={}; orbs=[]
for p in pts:
    if p in oid: continue
    o=sorted(orbit(p)); idx=len(orbs)+1; orbs.append(o)
    for q in o: oid[q]=idx
lines=[]
for a in range(0,n):
    for b in range(-n+1,n):
        if math.gcd(a,b)!=1: continue
        if a==0 and b!=1: continue
        if max(abs(a),abs(b))*2>n-1: continue
        g=defaultdict(list)
        for (x,y) in pts: g[b*x-a*y].append((x,y))
        for L in g.values():
            if len(L)>=3: lines.append(L)
cons=set(); clauses=set(); forced=set()
for L in lines:
    c=Counter(oid[p] for p in L)
    for v,m in c.items():
        if m>=3: forced.add(v)
    doubles=[v for v,m in c.items() if m==2]
    singles=[v for v,m in c.items() if m==1]
    for v in doubles:
        for u in c:
            if u!=v: clauses.add(tuple(sorted((-v,-u))))
    if len(c)>=3:
        allv=tuple(sorted(c))
        cons.add(allv)
s=Minicard()
for v in forced: s.add_clause([-v])
for cl in clauses: s.add_clause(list(cl))
for L in cons: s.add_atmost(list(L),2)
# rows: exactly 2 points per row -> in orbit terms count multiplicity
for r in range(n):
    c=Counter(oid[(x,r)] for x in range(n))
    lits=[]
    for v,m in c.items(): lits+= [v]*m
    # atmost2 handled by lines? rows are lines with a=0,b=1? ensure; atleast 2:
    neg=[-l for l in lits]
    s.add_atmost(neg,len(lits)-2)
for col in range(n):
    c=Counter(oid[(col,y)] for y in range(n))
    lits=[]
    for v,m in c.items(): lits+= [v]*m
    s.add_atmost([-l for l in lits],len(lits)-2)
print('orbits',len(orbs),'lines',len(lines),'cons',len(cons),flush=True)
if seed:
    random.seed(seed)
    ph=[v if random.random()<0.1 else -v for v in range(1,len(orbs)+1)]
    s.set_phases(ph)
ok=s.solve()
print('sat',ok)
if ok:
    m=s.get_model(); P=[]
    for o,v in zip(orbs,range(1,len(orbs)+1)):
        if m[v-1]>0: P+=o
    P=sorted(set(P)); print(len(P))
    open(f'/tmp/e1/ce861f571/w/sol_{sym}_{seed}.txt','w').write('\n'.join(f'{x} {y}' for x,y in P)+'\n')
