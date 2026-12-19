import sys, time
from pysat.solvers import Solver
L=int(sys.argv[1]); sname=sys.argv[2] if len(sys.argv)>2 else 'cadical195'
seedfile=sys.argv[3] if len(sys.argv)>3 else None
nv=[L]
def new():
    nv[0]+=1; return nv[0]
cl=[]
for d in range(1,L+1):
    K=L//d
    a,b=None,None  # even state; s0=0 -> a=T,b=F
    c=None
    for k in range(1,K+1):
        x=k*d
        if k%2==1:
            # from even state (a,b) ; a None means True, b None means False at k-1=0
            if k==1:
                c=x  # c<->x
            else:
                cl.append([-b,-x]); cl.append([a,x])
                cn=new()
                # cn <-> (x&a)|(-x&b)
                cl += [[-x,-a,cn],[x,-b,cn],[-cn,x,b],[-cn,-x,a]]
                c=cn
        else:
            an=new(); bn=new()
            cl += [[-an,x,c],[an,-x],[an,-c]]
            cl += [[-bn,x],[-bn,c],[bn,-x,-c]]
            a,b=an,bn
print('vars',nv[0],'clauses',len(cl),flush=True)
s=Solver(name=sname,bootstrap_with=cl)
if seedfile:
    vals=[int(t) for t in open(seedfile).read().split()]
    try:
        s.set_phases([ (i+1) if v>0 else -(i+1) for i,v in enumerate(vals[:L])])
    except Exception as e: print('nophase',e)
t=time.time(); r=s.solve(); print('res',r,time.time()-t,flush=True)
if r:
    m=s.get_model()
    seq=[1 if m[i]>0 else -1 for i in range(L)]
    open(f'/tmp/e1/c33e818af/w/sol_{L}_{sname}.txt','w').write('\n'.join(map(str,seq)))
