import numpy as np, time, sys
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix
D='/tmp/e2/rac7b6b63/'
def rd(f):
    L=open(D+f).read().split()[1:]; return {int(a):int(b) for a,b in (l.split(',') for l in L)}
R=rd('filas.csv');C=rd('columnas.csv');G=rd('diagonales.csv')
N=28;idx=lambda i,j:i*N+j
rows=[];lo=[];hi=[]
def add(coef,l,h): rows.append(coef);lo.append(l);hi.append(h)
for i in range(N): add({idx(i,j):1 for j in range(N)},R[i],R[i])
for j in range(N): add({idx(i,j):1 for i in range(N)},C[j],C[j])
for k in range(-27,28): add({idx(i,i-k):1 for i in range(N) if 0<=i-k<N},G[k],G[k])
for i in range(N-1):
    for j in range(N-1):
        add({idx(i,j):1,idx(i+1,j+1):1,idx(i,j+1):-1,idx(i+1,j):-1},-1e9,1)
        add({idx(i,j+1):1,idx(i+1,j):1,idx(i,j):-1,idx(i+1,j+1):-1},-1e9,1)
# HV-convex local: p off, left&right on -> no on in row above/below 3 cells; linear: x_l + x_r + x_u - x_p <= 2 for each u in neighbors above/below
for i in range(N):
    for j in range(N):
        for (a,b),(c,d),others in [((0,-1),(0,1),[(-1,0),(1,0)]),((-1,0),(1,0),[(0,-1),(0,1)])]:
            if not(0<=i+a<N and 0<=j+b<N and 0<=i+c<N and 0<=j+d<N): continue
            for (e,f) in others:
                if 0<=i+e<N and 0<=j+f<N:
                    add({idx(i+a,j+b):1,idx(i+c,j+d):1,idx(i+e,j+f):1,idx(i,j):-1},-1e9,2)
        # isolated
        nb=[idx(i+a,j+b) for a in(-1,0,1) for b in(-1,0,1) if (a,b)!=(0,0) and 0<=i+a<N and 0<=j+b<N]
        co={n:-1 for n in nb};co[idx(i,j)]=1;add(co,-1e9,0)
A=lil_matrix((len(rows),N*N))
for r,co in enumerate(rows):
    for k,v in co.items(): A[r,k]=v
np.random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 0)
a=np.load(D+"s/art.npy").ravel();c=-(a-0.5)
t=time.time()
res=milp(c,constraints=LinearConstraint(A.tocsr(),lo,hi),integrality=np.ones(N*N),bounds=Bounds(0,1),options={'time_limit':140,'disp':False})
print(res.status,res.message,time.time()-t)
if res.x is not None:
    img=np.round(res.x).reshape(N,N).astype(int);np.save(D+'s/m2.npy',img)
    print('\n'.join(''.join('#' if x else '.' for x in r) for r in img))
