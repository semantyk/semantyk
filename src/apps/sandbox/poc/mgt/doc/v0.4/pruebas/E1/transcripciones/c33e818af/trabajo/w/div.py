import sys, time, random, glob
from threading import Timer
from pysat.solvers import Solver
def enc(L):
    nv=[L]; cl=[]
    def new():
        nv[0]+=1; return nv[0]
    for d in range(1,L+1):
        K=L//d; a=b=c=None
        for k in range(1,K+1):
            x=k*d
            if k%2==1:
                if k==1: c=x
                else:
                    cl.append([-b,-x]); cl.append([a,x]); cn=new()
                    cl += [[-x,-a,cn],[x,-b,cn],[-cn,x,b],[-cn,-x,a]]; c=cn
            else:
                an=new(); bn=new()
                cl += [[-an,x,c],[an,-x],[an,-c],[-bn,x],[-bn,c],[bn,-x,-c]]; a,b=an,bn
    return cl
seed=int(sys.argv[1]); random.seed(seed)
targets=[int(t) for t in sys.argv[2].split(',')]
budget=float(sys.argv[3]); total=float(sys.argv[4]); sname=sys.argv[5] if len(sys.argv)>5 else 'cadical195'
CL={L:enc(L) for L in set(targets)}
t0=time.time()
def load(f): return [int(t) for t in open(f).read().split()]
while time.time()-t0<total:
    files=sorted(glob.glob('/tmp/e1/c33e818af/w/sol_*.txt'),key=lambda f:-len(load(f)))
    base=random.choice(files[:2]); vals=load(base)
    L=random.choice([t for t in targets])
    flip=random.choice([0.0,0.02,0.05,0.1,0.2])
    ph=[]
    for i in range(L):
        v=vals[i] if i<len(vals) else random.choice([1,-1])
        if random.random()<flip: v=-v
        ph.append((i+1) if v>0 else -(i+1))
    s=Solver(name=sname,bootstrap_with=CL[L])
    s.set_phases(ph)
    tm=Timer(min(budget,total-(time.time()-t0)+1),lambda: (s.interrupt() if s.solver else None)); tm.start()
    t=time.time(); r=s.solve_limited(expect_interrupt=True); tm.cancel()
    print(L,len(vals),flip,r,round(time.time()-t,1),flush=True)
    if r:
        m=s.get_model(); seq=[1 if m[i]>0 else -1 for i in range(L)]
        open(f'/tmp/e1/c33e818af/w/sol_{L}_s{seed}_{int(time.time())}.txt','w').write('\n'.join(map(str,seq)))
    s.delete()
