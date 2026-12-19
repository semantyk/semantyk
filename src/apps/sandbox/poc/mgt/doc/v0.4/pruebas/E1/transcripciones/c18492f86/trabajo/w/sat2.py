import sys, time
from pysat.solvers import Solver
L=int(sys.argv[1]); name=sys.argv[2] if len(sys.argv)>2 else 'cadical153'
cnt=[L]
def nv():
    cnt[0]+=1; return cnt[0]
X=lambda i:i  # var i true => +1
cl=[]
for d in range(1,L+1):
    m=L//d
    prev={0:None}  # value->var (None = true)
    for j in range(1,m+1):
        x=X(j*d)
        vals=[v for v in range(-2,3) if (v-j)%2==0]
        cur={v:nv() for v in vals}
        for v,pv in prev.items():
            pre=[] if pv is None else [-pv]
            for s,lit in ((1,x),(-1,-x)):
                w=v+s
                if w in cur: cl.append(pre+[-lit,cur[w]])
                else: cl.append(pre+[-lit])
        # at most one
        vs=list(cur.values())
        for a in range(len(vs)):
            for b in range(a+1,len(vs)): cl.append([-vs[a],-vs[b]])
        prev=cur
cl.append([1])  # symmetry x1=+1
t=time.time()
with Solver(name=name,bootstrap_with=cl) as s:
    if len(sys.argv)>3:
        p=[int(t) for t in open(sys.argv[3]).read().split()]
        s.set_phases([ (i+1)*p[i] for i in range(len(p))])
    r=s.solve()
    print(r,time.time()-t,file=sys.stderr)
    if r:
        m=s.get_model()
        open(f'/tmp/e1/c18492f86/w/sol{L}.txt','w').write(' '.join('1' if m[i-1]>0 else '-1' for i in range(1,L+1)))
