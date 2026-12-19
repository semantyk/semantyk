import sys,json,time
from pysat.solvers import Solver
from pysat.card import CardEnc,EncType
E=[tuple(map(int,l.split())) for l in open('w/g.txt')]
cl=json.load(open('w/clique.json'))
n=250
def solve(k,tl):
    v=lambda i,c:i*k+c+1
    s=Solver(name='cd19')
    for i in range(n):
        s.add_clause([v(i,c) for c in range(k)])
    for a,b in E:
        for c in range(k): s.add_clause([-v(a,c),-v(b,c)])
    for idx,i in enumerate(cl): s.add_clause([v(i,idx)])
    import threading
    t=threading.Timer(tl,lambda:s.interrupt()); t.start()
    r=s.solve_limited(expect_interrupt=True); t.cancel()
    if r:
        m=set(x for x in s.get_model() if x>0)
        col=[next(c for c in range(k) if v(i,c) in m) for i in range(n)]
        return col
    return r
for k in map(int,sys.argv[1:]):
    t=time.time(); r=solve(k,165)
    print(k, 'SAT' if isinstance(r,list) else r, round(time.time()-t,1),flush=True)
    if isinstance(r,list): json.dump({"color":r},open(f'w/sol{k}.json','w'))
