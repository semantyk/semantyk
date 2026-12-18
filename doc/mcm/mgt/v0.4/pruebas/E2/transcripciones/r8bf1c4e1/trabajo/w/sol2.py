import csv, math, random, json, sys, time
R=list(csv.DictReader(open('clientes.csv')))
n=len(R)
X=[float(r['x']) for r in R];Y=[float(r['y']) for r in R]
S=[float(r['servicio']) for r in R];A=[float(r['abre']) for r in R];B=[float(r['cierra']) for r in R]
D=[[math.hypot(X[i]-X[j],Y[i]-Y[j]) for j in range(n)] for i in range(n)]
def evalr(route):
    t=0;p=0;d=0;late=0
    for c in route:
        t+=D[p][c];d+=D[p][c]
        if t>B[c]: late+=t-B[c]
        t=max(t,A[c])+S[c];p=c
    t+=D[p][0];d+=D[p][0]
    if t>B[0]: late+=t-B[0]
    return d,late
def nn():
    un=set(range(1,n));route=[];
    while un:
        best=None
        for c in sorted(un,key=lambda c:D[route[-1] if route else 0][c]):
            rest=sorted(un-{c},key=lambda k:B[k])
            if evalr(route+[c]+rest)[1]==0: best=c;break
        route.append(best);un.remove(best)
    return route
base=nn();print('base',evalr(base))
def cost(r,W):
    d,l=evalr(r);return d+W*l
seed=int(sys.argv[1]) if len(sys.argv)>1 else 0
random.seed(seed)
TL=float(sys.argv[2]) if len(sys.argv)>2 else 60
def ls(r,W):
    cur=cost(r,W);improved=True
    while improved:
        improved=False
        m=len(r)
        # or-opt segments 1..3
        for L in (1,2,3):
            for i in range(m-L+1):
                seg=r[i:i+L];rest=r[:i]+r[i+L:]
                for j in range(len(rest)+1):
                    if j==i: continue
                    for sg in (seg,seg[::-1]) if L>1 else (seg,):
                        nr=rest[:j]+sg+rest[j:]
                        c=cost(nr,W)
                        if c<cur-1e-9: r=nr;cur=c;improved=True;break
                    if improved:break
                if improved:break
            if improved:break
        if improved: continue
        for i in range(m-1):
            for j in range(i+1,min(m,i+15)):
                nr=r[:i]+r[i:j+1][::-1]+r[j+1:]
                c=cost(nr,W)
                if c<cur-1e-9: r=nr;cur=c;improved=True;break
            if improved:break
    return r,cur
W=100.0
init=json.load(open('w/r12.json'))['ruta']
best=init[:];bd=evalr(best)[0]
cur,cc=ls(init[:],W)
t0=time.time()
while time.time()-t0<TL:
    r=cur[:]
    k=random.randint(2,7)
    for _ in range(k):
        i=random.randrange(len(r));c=r.pop(i);j=max(0,min(len(r),i+random.randint(-12,12)));r.insert(j,c)
    r,c=ls(r,W)
    d,l=evalr(r)
    if l==0 and d<bd-1e-9:
        best=r[:];bd=d;print('best',bd,time.time()-t0,flush=True);json.dump({'ruta':best},open(f'w/r{seed}.json','w'))
    if c<cc+ 2*random.random(): cur,cc=r,c
    if random.random()<0.02 and bd<cc: cur=best[:];cc=cost(cur,W)
print('final',bd,evalr(best))
json.dump({'ruta':best},open(f'w/r{seed}.json','w'))
