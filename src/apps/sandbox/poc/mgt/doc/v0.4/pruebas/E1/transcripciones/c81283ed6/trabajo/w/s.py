import random, sys
n=10
def jm(n, steps, rng):
    # Jacobson-Matthews on incidence cube
    M=[[[1 if (i+j)%n==k else 0 for k in range(n)] for j in range(n)] for i in range(n)]
    proper=True; imp=None
    for _ in range(steps):
        if proper:
            while True:
                x,y,z=rng.randrange(n),rng.randrange(n),rng.randrange(n)
                if M[x][y][z]==0: break
            x1=[i for i in range(n) if M[i][y][z]==1][0]
            y1=[j for j in range(n) if M[x][j][z]==1][0]
            z1=[k for k in range(n) if M[x][y][k]==1][0]
        else:
            x,y,z=imp
            x1=rng.choice([i for i in range(n) if M[i][y][z]==1])
            y1=rng.choice([j for j in range(n) if M[x][j][z]==1])
            z1=rng.choice([k for k in range(n) if M[x][y][k]==1])
        M[x][y][z]+=1; M[x][y1][z1]+=1; M[x1][y][z1]+=1; M[x1][y1][z]+=1
        M[x][y][z1]-=1; M[x][y1][z]-=1; M[x1][y][z]-=1; M[x1][y1][z1]-=1
        if M[x1][y1][z1]==-1: proper=False; imp=(x1,y1,z1)
        else: proper=True
    while not proper:
        x,y,z=imp
        x1=rng.choice([i for i in range(n) if M[i][y][z]==1])
        y1=rng.choice([j for j in range(n) if M[x][j][z]==1])
        z1=rng.choice([k for k in range(n) if M[x][y][k]==1])
        M[x][y][z]+=1; M[x][y1][z1]+=1; M[x1][y][z1]+=1; M[x1][y1][z]+=1
        M[x][y][z1]-=1; M[x][y1][z]-=1; M[x1][y][z]-=1; M[x1][y1][z1]-=1
        if M[x1][y1][z1]==-1: imp=(x1,y1,z1)
        else: proper=True
    return [[[k for k in range(n) if M[i][j][k]==1][0] for j in range(n)] for i in range(n)]

def transversals(L):
    res=[]
    def rec(r,usedc,useds,path):
        if r==n: res.append(tuple(path)); return
        for c in range(n):
            if not usedc>>c&1:
                s=L[r][c]
                if not useds>>s&1:
                    path.append(c); rec(r+1,usedc|1<<c,useds|1<<s,path); path.pop()
    rec(0,0,0,[]); return res

def cover(L,T):
    # choose 10 disjoint transversals; cells r*n+c
    byCell={}
    masks=[]
    for t in T:
        m=0
        for r,c in enumerate(t): m|=1<<(r*n+c)
        masks.append(m)
    # transversals through row0 col c: partition by first cell
    groups=[[] for _ in range(n)]
    for idx,t in enumerate(T): groups[t[0]].append(idx)
    sol=[]
    import time
    t0=time.time()
    def rec(used,k):
        if time.time()-t0>20: return False
        if k==n: return True
        # pick uncovered cell in row 0? all have row0. choose uncovered cell with fewest options: just next column of row0
        c=[c for c in range(n) if not used>>c&1]
        # choose group with fewest compatible
        best=None;bl=None
        for cc in c:
            cand=[i for i in groups[cc] if masks[i]&used==0]
            if bl is None or len(cand)<len(bl): best,bl=cc,cand
            if not cand: return False
        for i in bl:
            sol.append(i)
            if rec(used|masks[i],k+1): return True
            sol.pop()
        return False
    if rec(0,0): return [T[i] for i in sol]
    return None

for seed in range(int(sys.argv[1]),int(sys.argv[1])+200):
    rng=random.Random(seed)
    L=jm(n,3000,rng)
    T=transversals(L)
    print(seed,len(T),flush=True)
    if len(T)<n: continue
    S=cover(L,T)
    if S:
        L2=[[0]*n for _ in range(n)]
        for k,t in enumerate(S):
            for r,c in enumerate(t): L2[r][c]=k
        with open('/tmp/e1/c81283ed6/w/ans.txt','w') as f:
            for row in L+L2: f.write(' '.join(map(str,row))+'\n')
        print("FOUND",seed); break
