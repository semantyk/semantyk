import itertools, threading, sys
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
n=10
g=lambda x:(x+1)%7 if x<7 else x
p=IDPool()
def rep(t):
    best=t;cur=t
    for _ in range(6):
        cur=tuple(g(a) if idx>0 or True else a for idx,a in enumerate(cur))
        best=min(best,cur)
    return best
def X(m,i,j,k): return p.id(('x',m)+rep((i,j,k)))
def Y(i,j,s,t): return p.id(('y',)+rep((i,j,s,t)))
cl=[]
def eo(l):
    cl.extend(CardEnc.equals(lits=l,bound=1,vpool=p,encoding=EncType.seqcounter).clauses)
R=range(n)
for m in (1,2):
    for i in R:
        for j in R: eo([X(m,i,j,k) for k in R])
    for i in R:
        for k in R: eo([X(m,i,j,k) for j in R])
    for j in R:
        for k in R: eo([X(m,i,j,k) for i in R])
for i in R:
    for j in R:
        for s in R:
            for t in R:
                y=Y(i,j,s,t); cl.append([-y,X(1,i,j,s)]); cl.append([-y,X(2,i,j,t)])
for s in R:
    for t in R: cl.append([Y(i,j,s,t) for i in R for j in R])
# dedupe
cl=[list(c) for c in set(tuple(sorted(set(c))) for c in cl)]
print(len(cl),p.top,flush=True)
S=Solver(name=sys.argv[1] if len(sys.argv)>1 else 'cd15',bootstrap_with=cl)
tm=threading.Timer(160,lambda:S.interrupt()); tm.start()
r=S.solve_limited(expect_interrupt=True); tm.cancel()
print(r)
if r:
    m=set(x for x in S.get_model() if x>0)
    out=[]
    for mm in (1,2):
        for i in R: out.append([next(k for k in R if X(mm,i,j,k) in m) for j in R])
    open('/tmp/e1/cf5699320/w/ans.txt','w').write('\n'.join(' '.join(map(str,r)) for r in out)+'\n')
    print('\n'.join(' '.join(map(str,r)) for r in out))
