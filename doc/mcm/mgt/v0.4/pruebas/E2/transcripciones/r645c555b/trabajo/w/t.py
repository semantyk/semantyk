import sys,json,random,time
k=int(sys.argv[1]); seed=int(sys.argv[2]); T=float(sys.argv[3])
random.seed(seed)
E=[tuple(map(int,l.split())) for l in open('w/g.txt')]
n=250; adj=[[] for _ in range(n)]
for a,b in E: adj[a].append(b); adj[b].append(a)
init=json.load(open(sys.argv[4]))['color']
# merge color 20 -> random
col=[c if c<k else random.randrange(k) for c in init]
g=[[0]*k for _ in range(n)]
for i in range(n):
    for j in adj[i]: g[i][col[j]]+=1
f=sum(g[i][col[i]] for i in range(n))//2
tabu=[[0]*k for _ in range(n)]
it=0; t0=time.time(); best=f
while f>0 and time.time()-t0<T:
    it+=1
    bd=10**9; mv=[]
    for i in range(n):
        gi=g[i]; ci=col[i]; cur=gi[ci]
        if cur==0: continue
        ti=tabu[i]
        for c in range(k):
            if c==ci: continue
            d=gi[c]-cur
            if ti[c]>it and f+d>=best: continue
            if d<bd: bd=d; mv=[(i,c)]
            elif d==bd: mv.append((i,c))
    if not mv: continue
    i,c=random.choice(mv); old=col[i]
    col[i]=c; f+=bd
    for j in adj[i]: g[j][old]-=1; g[j][c]+=1
    nconf=sum(1 for x in range(n) if g[x][col[x]]>0)
    tabu[i][old]=it+int(0.6*nconf)+random.randint(0,9)
    if f<best: best=f
print(k,seed,'f',f,'it',it,round(time.time()-t0,1),flush=True)
if f==0: json.dump({"color":col},open(f'w/tab{k}_{seed}.json','w'))
