import sys, time, random
from pysat.solvers import Solver
L=int(sys.argv[1]); name=sys.argv[2] if len(sys.argv)>2 else 'cadical153'
hint=None
mul={}
for a in sys.argv[3:]:
    if a.startswith('m'):
        f=a[1:].split(':'); mul[int(f[0])]=(int(f[1]), int(f[2]) if len(f)>2 else L)
    else: hint=a
C=2
nv=L
def new():
    global nv; nv+=1; return nv
cls=[]
for d in range(1,L//2+1):
    m=L//d
    prev={0:None}  # None = true
    for k in range(1,m+1):
        x=k*d
        cur={}
        for v in range(-C,C+1):
            if (v+k)%2==0: cur[v]=new()
        for v,s in prev.items():
            pre=[] if s is None else [-s]
            for xs,dv in ((x,1),(-x,-1)):
                nv2=v+dv
                if nv2 in cur:
                    cls.append(pre+[-xs, cur[nv2]])  # s & lit -> cur
                else:
                    cls.append(pre+[-xs])
        # at most one among cur
        vs=list(cur.values())
        for i in range(len(vs)):
            for j in range(i+1,len(vs)):
                cls.append([-vs[i],-vs[j]])
        cls.append(vs[:])
        prev=cur
cls.append([1])
for p,(c,B) in mul.items():
    for n in range(1,min(L,B)//p+1):
        if c==1: cls+= [[-n,p*n],[n,-p*n]]
        else: cls+= [[n,p*n],[-n,-p*n]]
t=time.time()
s=Solver(name=name,bootstrap_with=cls)
if hint:
    h=[int(v) for v in open(hint).read().split()]
    try: s.set_phases([ (i+1) if h[i]>0 else -(i+1) for i in range(min(len(h),L))])
    except Exception as e: print('nophase',e)
r=s.solve()
print(L,name,sys.argv[3:],r,round(time.time()-t,1),file=sys.stderr)
if r:
    mdl=s.get_model()
    out=' '.join('1' if mdl[i]>0 else '-1' for i in range(L))
    open(f'/tmp/e1/c9b811695/w/sol{L}.txt','w').write(out)
