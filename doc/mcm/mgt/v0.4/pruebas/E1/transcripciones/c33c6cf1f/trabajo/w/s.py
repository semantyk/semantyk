import random, sys
n=10
def rand_latin(seed):
    # Jacobson-Matthews is complex; use random row permutation completion via backtracking
    random.seed(seed)
    L=[[-1]*n for _ in range(n)]
    cols=[set() for _ in range(n)]
    def fill(r):
        if r==n: return True
        # random perfect matching row: backtrack
        row=[-1]*n; used=set()
        order=list(range(n))
        def bt(c):
            if c==n: return True
            syms=[s for s in range(n) if s not in used and s not in cols[c]]
            random.shuffle(syms)
            for s in syms:
                row[c]=s; used.add(s)
                if bt(c+1): return True
                used.discard(s)
            return False
        for _ in range(50):
            if bt(0):
                L[r]=row[:]
                for c in range(n): cols[c].add(row[c])
                if fill(r+1): return True
                for c in range(n): cols[c].discard(row[c])
            return False
        return False
    assert fill(0)
    return L
def transversals(L):
    res=[]
    path=[]
    def bt(r,usedc,useds):
        if r==n: res.append(path[:]); return
        for c in range(n):
            if not (usedc>>c)&1 and not (useds>>L[r][c])&1:
                path.append(c); bt(r+1,usedc|1<<c,useds|1<<L[r][c]); path.pop()
    bt(0,0,0); return res
def cover(T):
    # exact cover of cells by n transversals; cell (r, T[r])
    bycell={}
    for i,t in enumerate(T):
        bycell.setdefault((0,t[0]),[]).append(i)
    chosen=[]
    def bt(used):
        if len(chosen)==n: return True
        # first row-0 column not covered
        c0=next(c for c in range(n) if not any(T[k][0]==c for k in chosen))
        for i in bycell.get((0,c0),[]):
            t=T[i]
            if all(not used[r][t[r]] for r in range(n)):
                for r in range(n): used[r][t[r]]=True
                chosen.append(i)
                if bt(used): return True
                chosen.pop()
                for r in range(n): used[r][t[r]]=False
        return False
    used=[[False]*n for _ in range(n)]
    return [T[i] for i in chosen] if bt(used) else None
for seed in range(int(sys.argv[1]),10**6):
    L=rand_latin(seed)
    T=transversals(L)
    C=cover(T)
    print(seed,len(T),C is not None,flush=True)
    if C:
        M=[[0]*n for _ in range(n)]
        for k,t in enumerate(C):
            for r in range(n): M[r][t[r]]=k
        with open('/tmp/e1/c33c6cf1f/w/ans.txt','w') as f:
            for R in L+M: f.write(' '.join(map(str,R))+'\n')
        break
