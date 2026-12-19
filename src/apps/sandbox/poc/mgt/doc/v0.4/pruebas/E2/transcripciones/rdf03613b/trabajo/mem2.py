import sys,time,json,numpy as np
sys.path.insert(0,'/tmp/e2/rdf03613b')
from tabu import *
seed=int(sys.argv[1]); T=float(sys.argv[2]); t1,t2=int(sys.argv[3]),int(sys.argv[4]); IT=int(sys.argv[5]); P=int(sys.argv[6]); files=sys.argv[7:]
rng=np.random.default_rng(seed); t0=time.time()
pop=[]
for f in files:
    x=np.array(json.load(open(f))['lado'])
    pop.append((value(x),x))
while len(pop)<P:
    b,bx=tabu(rng.integers(0,2,n),IT,rng,(t1,t2)); pop.append((b,bx))
print('init',sorted(p[0] for p in pop),round(time.time()-t0),flush=True)
B=max(p[0] for p in pop)
while time.time()-t0<T:
    i,j=rng.choice(len(pop),2,replace=False)
    a=pop[i][1]; c=pop[j][1]
    if (a!=c).sum()>n/2: c=1-c
    child=np.where(a==c,a,rng.integers(0,2,n))
    b,bx=tabu(child,IT,rng,(t1,t2))
    w=min(range(len(pop)),key=lambda k:pop[k][0])
    dup=any(min((p[1]!=bx).sum(),(p[1]==bx).sum())==0 for p in pop)
    if b>pop[w][0] and not dup: pop[w]=(b,bx)
    if b>B: B=b; print('best',B,round(time.time()-t0),flush=True)
bb=max(pop,key=lambda p:p[0])
assert value(bb[1])==bb[0]
json.dump({'lado':[int(v) for v in bb[1]]},open(f'/tmp/e2/rdf03613b/m2_{seed}.json','w'))
print('final',bb[0],sorted(p[0] for p in pop))
