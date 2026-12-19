import sys; sys.path.insert(0,'/tmp/e2/rb924c2ea/s')
from rcp import *
seed=int(sys.argv[1]); TL=float(sys.argv[2]); src=sys.argv[3]; random.seed(seed)
t0=time.time()
cur=json.load(open(src))['inicio']; cm=ms(cur); best=cur; bm=cm
it=0; csec=10**12
while time.time()-t0<TL:
    it+=1
    key=[cur[j]+random.random()*0.9 for j in range(n)]
    r=random.random()
    if r<0.5:
        a=random.randint(0,cm); w=random.randint(5,25)
        for j in range(n):
            if a<=cur[j]<a+w: key[j]=a+random.random()*w
    elif r<0.8:
        for j in random.sample(range(n),random.randint(1,4)): key[j]+=random.gauss(0,8)
    else:
        for j in range(n): key[j]+=random.gauss(0,2)
    st=sgs(topo_from_prio(key,pred,succ),pred,succ); st=fbi(st); m=ms(st)
    sec=sum((x+dur[j])**2 for j,x in enumerate(st))
    if m<cm or (m==cm and (sec<=csec or random.random()<0.02)) or (m==cm+1 and random.random()<0.003): cur,cm,csec=st,m,sec
    if m<bm:
        best,bm=st,m; print(seed,round(time.time()-t0),m,it,flush=True)
        json.dump({'inicio':[int(x) for x in st]},open('/tmp/e2/rb924c2ea/sb_%d.json'%seed,'w'))
print('final',seed,bm,it)
