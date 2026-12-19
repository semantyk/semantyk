import numpy as np, pandas as pd, time, sys
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix, csr_matrix
P="/mnt/project-files/mgt/pruebas/E2/problemas/E21/publico/"
f=pd.read_csv(P+"filas.csv").suma.values; c=pd.read_csv(P+"columnas.csv").suma.values; d=pd.read_csv(P+"diagonales.csv").suma.values
N=len(f)
real=np.array([[ch=="1" for ch in l.strip()] for l in open("/home/user/.e2k/problemas/E21/clave/imagen_real.txt")])
def err(img): return (img!=real).sum()/real.sum()
# naive backprojection
ii,jj=np.mgrid[0:N,0:N]
lenf=N; lend=np.array([N-abs(k) for k in range(-(N-1),N)])
bp=f[ii]/N+c[jj]/N+d[ii-jj+N-1]/lend[ii-jj+N-1]
n=f.sum(); thr=np.sort(bp.ravel())[::-1][n-1]
naive=bp>=thr
print("naive err",err(naive))
# MILP min perimeter
nv=N*N
edges=[]
for i in range(N):
  for j in range(N):
    if i+1<N: edges.append((i*N+j,(i+1)*N+j))
    if j+1<N: edges.append((i*N+j,i*N+j+1))
ne=len(edges); nt=nv+ne
rows=[];lb=[];ub=[]
A=lil_matrix((N+N+2*N-1+2*ne,nt))
r=0
for i in range(N):
  for j in range(N): A[r,i*N+j]=1
  lb.append(f[i]);ub.append(f[i]);r+=1
for j in range(N):
  for i in range(N): A[r,i*N+j]=1
  lb.append(c[j]);ub.append(c[j]);r+=1
for k in range(-(N-1),N):
  for i in range(N):
    j=i-k
    if 0<=j<N: A[r,i*N+j]=1
  lb.append(d[k+N-1]);ub.append(d[k+N-1]);r+=1
for e,(a,b) in enumerate(edges):
  A[r,nv+e]=1;A[r,a]=-1;A[r,b]=1;lb.append(0);ub.append(np.inf);r+=1
  A[r,nv+e]=1;A[r,a]=1;A[r,b]=-1;lb.append(0);ub.append(np.inf);r+=1
cost=np.r_[np.zeros(nv),np.ones(ne)]
t=time.time()
res=milp(cost,constraints=LinearConstraint(csr_matrix(A),lb,ub),integrality=np.r_[np.ones(nv),np.zeros(ne)],bounds=Bounds(0,1),options={"time_limit":120})
print(res.status,res.message,time.time()-t)
img=res.x[:nv].reshape(N,N)>0.5
print("milp err",err(img))
for l in img: print("".join("#" if x else "." for x in l))
