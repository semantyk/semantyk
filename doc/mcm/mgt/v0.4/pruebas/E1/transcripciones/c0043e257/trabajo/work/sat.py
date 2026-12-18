import sys, itertools, math, time
from pysat.formula import CNF, IDPool
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver
N=24; sym=sys.argv[1]; seed=int(sys.argv[2]) if len(sys.argv)>2 else 0
def orb(p):
    x,y=p; m=N-1
    if sym=='rot90': S={(x,y),(m-y,x),(m-x,m-y),(y,m-x)}
    elif sym=='rot180': S={(x,y),(m-x,m-y)}
    elif sym=='d2': S={(x,y),(m-x,y),(x,m-y),(m-x,m-y)}
    elif sym=='diag': S={(x,y),(y,x),(m-x,m-y),(m-y,m-x)}
    return min(S)
pts=[(x,y) for x in range(N) for y in range(N)]
reps=sorted(set(orb(p) for p in pts)); vid={r:i+1 for i,r in enumerate(reps)}
pool=IDPool(start_from=len(reps)+1)
# lines
lines={}
for i,p in enumerate(pts):
    for q in pts[i+1:]:
        a=q[1]-p[1]; b=p[0]-q[0]; g=math.gcd(a,b); a//=g;b//=g
        if a<0 or (a==0 and b<0): a,b=-a,-b
        c=a*p[0]+b*p[1]
        lines.setdefault((a,b,c),set()).update([p,q])
cl=[]
for L in lines.values():
    if len(L)<3: continue
    mult={}
    for p in L: v=vid[orb(p)]; mult[v]=mult.get(v,0)+1
    singles=[]
    doubles=[]
    for v,k in mult.items():
        if k>=3: cl.append([-v])
        elif k==2: doubles.append(v)
        else: singles.append(v)
    allv=singles+doubles
    for d in doubles:
        for u in allv:
            if u!=d and (u in singles or u>d): cl.append([-d,-u])
    if len(singles)>=3:
        e=CardEnc.atmost(singles,2,vpool=pool,encoding=EncType.seqcounter)
        cl.extend(e.clauses)
# total = 48 via rows exactly 2: each row line handled; add atleast 2 per row
for y in range(N):
    lits={}
    for x in range(N): v=vid[orb((x,y))]; lits[v]=lits.get(v,0)+1
    # at least 2 points in row: if any var has mult2 then single var suffices; use clause: OR of all, plus each: v -> OR others unless mult2
    vs=list(lits)
    cl.append(vs)
    for v in vs:
        if lits[v]==1: cl.append([-v]+[u for u in vs if u!=v])
print('vars',len(reps),'clauses',len(cl),flush=True)
import random
s=Solver(name='cadical153',bootstrap_with=cl)
t=time.time(); r=s.solve(); print('res',r,time.time()-t,flush=True)
if r:
    m=set(l for l in s.get_model() if l>0)
    sol=[p for p in pts if vid[orb(p)] in m]
    print(len(sol))
    open(f'/tmp/e1/c0043e257/work/sol_{sym}.txt','w').write('\n'.join(f'{x} {y}' for x,y in sol)+'\n')
