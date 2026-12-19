import sys; sys.path.insert(0,'/tmp/e2/rb924c2ea/s')
from rcp import *
seed=int(sys.argv[1]); TL=float(sys.argv[2]); random.seed(seed)
t0=time.time()
def evalk(key):
    o=topo_from_prio(key,pred,succ); st=sgs(o,pred,succ); st=fbi(st); return ms(st),st
pop=[]
for i in range(30):
    key=[random.random() for _ in range(n)]
    m,st=evalk(key); key=[s+random.random()*0.5 for s in st]  # rekey by starts
    pop.append((m,key,st))
best=min(pop,key=lambda x:x[0])
while time.time()-t0<TL:
    pop.sort(key=lambda x:x[0])
    a=random.choice(pop[:10]); b=random.choice(pop)
    k=[(a[1][j] if random.random()<0.7 else b[1][j]) for j in range(n)]
    for j in range(n):
        if random.random()<0.05: k[j]+=random.gauss(0,3)
    m,st=evalk(k); k=[s+random.random()*0.5 for s in st]
    if m<pop[-1][0] and all(m!=p[0] or p[1]!=k for p in pop): pop[-1]=(m,k,st)
    if m<best[0]: best=(m,k,st); print(seed,round(time.time()-t0),m,flush=True); json.dump({'inicio':[int(x) for x in st]},open('/tmp/e2/rb924c2ea/sol_%d.json'%seed,'w'))
json.dump({'inicio':[int(x) for x in best[2]]},open('/tmp/e2/rb924c2ea/sol_%d.json'%seed,'w'))
print('final',seed,best[0])
