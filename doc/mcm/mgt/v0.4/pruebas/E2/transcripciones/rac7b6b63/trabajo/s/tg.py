import numpy as np, itertools, json, sys
from pysat.solvers import Glucose4
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from scipy.spatial import ConvexHull
from scipy.ndimage import label
D='/tmp/e2/rac7b6b63/'
def rd(f): 
    L=open(D+f).read().split()[1:]; return {int(a):int(b) for a,b in (l.split(',') for l in L)}
R=rd('filas.csv');C=rd('columnas.csv');G=rd('diagonales.csv')
N=28
pool=IDPool()
X=[[pool.id(('x',i,j)) for j in range(N)] for i in range(N)]
cls=[]
def card(lits,k):
    if not lits:
        assert k==0;return
    if k==0:
        for l in lits: cls.append([-l]); return
    if k==len(lits):
        for l in lits: cls.append([l]); return
    e=CardEnc.equals(lits=lits,bound=k,vpool=pool,encoding=EncType.seqcounter)
    cls.extend(e.clauses)
for i in range(N): card([X[i][j] for j in range(N)],R[i])
for j in range(N): card([X[i][j] for i in range(N)],C[j])
for k in range(-27,28): card([X[i][i-k] for i in range(N) if 0<=i-k<N],G[k])
def v(i,j): return X[i][j] if 0<=i<N and 0<=j<N else None
ring=[(-1,-1),(-1,0),(-1,1),(0,1),(1,1),(1,0),(1,-1),(0,-1)]
bad=[]
for m in range(256):
    on=[ring[t] for t in range(8) if m>>t&1]
    S=set(on)
    # components in ring (8-adj among ring cells)
    seen=set();comps=[]
    for s in on:
        if s in seen: continue
        st=[s];comp={s};seen.add(s)
        while st:
            a=st.pop()
            for b in S:
                if b not in seen and max(abs(a[0]-b[0]),abs(a[1]-b[1]))==1:
                    seen.add(b);comp.add(b);st.append(b)
        comps.append(comp)
    if any((-a,-b) in c for c in comps for (a,b) in c): bad.append(m)
for i in range(N):
    for j in range(N):
        # 2x2 diag
        if i+1<N and j+1<N:
            a,b,c,d=X[i][j],X[i][j+1],X[i+1][j],X[i+1][j+1]
            cls.append([-a,-d,b,c]); cls.append([-b,-c,a,d])
        # isolated pixel
        nb=[v(i+a,j+b) for a,b in ring if v(i+a,j+b)]
        cls.append([-X[i][j]]+nb)
        for m in bad:
            cl=[X[i][j]];ok=True
            for t in range(8):
                q=v(i+ring[t][0],j+ring[t][1])
                if m>>t&1:
                    if q is None: ok=False;break
                    cl.append(-q)
                else:
                    if q is not None: cl.append(q)
            if ok: cls.append(cl)
import time;print("clauses",len(cls),flush=True);t=time.time()
s=Glucose4(bootstrap_with=cls)
A=np.load(D+"s/art.npy");s.set_phases([X[i][j] if A[i,j] else -X[i][j] for i in range(N) for j in range(N)])
print("first",s.solve(),time.time()-t,flush=True);M=s.get_model();ms=set(l for l in M if l>0);img=np.array([[1 if X[i][j] in ms else 0 for j in range(N)] for i in range(N)]);np.save(D+"s/g.npy",img);print("\n".join("".join("#" if v else "." for v in r) for r in img));sys.exit()
def check(img):
    lab,n=label(img,structure=np.ones((3,3)))
    probs=[]
    for c in range(1,n+1):
        pts=np.argwhere(lab==c)
        msg=None
        if len(pts)<12: msg='small'
        else:
            l4,n4=label(lab==c)
            if n4!=1: msg='not4'
            else:
                P=pts+0.5
                try:
                    h=ConvexHull(P);A=h.equations
                    i0,j0=pts.min(0);i1,j1=pts.max(0)
                    for a in range(i0,i1+1):
                        for b in range(j0,j1+1):
                            if lab[a,b]!=c and np.all(A[:,:2]@np.array([a+.5,b+.5])+A[:,2]<=1e-9):
                                msg='nonconvex';break
                        if msg:break
                except Exception: pass
        if msg: probs.append((c,msg,pts))
    return n,lab,probs
it=0;sols=[]
while s.solve():
    it+=1
    M=s.get_model();ms=set(l for l in M if l>0)
    img=np.array([[1 if X[i][j] in ms else 0 for j in range(N)] for i in range(N)])
    n,lab,probs=check(img)
    if not probs and n==4:
        sols.append(img.copy()); print('SOL',it,flush=True)
        for r in img: print(''.join(map(str,r)))
        s.add_clause([-X[i][j] if img[i,j] else X[i][j] for i in range(N) for j in range(N)])
        if len(sols)>=5: break
        continue
    if not probs:
        # wrong count: block whole image
        s.add_clause([-X[i][j] if img[i,j] else X[i][j] for i in range(N) for j in range(N)])
    for c,msg,pts in probs:
        Sset=set(map(tuple,pts))
        cl=[-X[a][b] for a,b in Sset]
        bd=set()
        for a,b in Sset:
            for da in(-1,0,1):
                for db in(-1,0,1):
                    q=(a+da,b+db)
                    if q not in Sset and 0<=q[0]<N and 0<=q[1]<N: bd.add(q)
        cl+=[X[a][b] for a,b in bd]
        s.add_clause(cl)
    np.save(D+"s/last.npy",img)
    if it%50==0: print('it',it,n,[p[1] for p in probs],flush=True)
    if it>20000: break
print('done',it,len(sols))
np.save(D+'s/sols.npy',np.array(sols))
