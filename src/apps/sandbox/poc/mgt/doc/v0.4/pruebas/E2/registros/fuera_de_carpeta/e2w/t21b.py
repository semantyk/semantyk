import numpy as np, time, sys, importlib.util
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import coo_matrix
spec=importlib.util.spec_from_file_location("g","/home/user/.e2k/problemas/E21/clave/generar.py"); g=importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
N=int(sys.argv[1]);K=int(sys.argv[2]);dirs=sys.argv[3].split(",");noise=float(sys.argv[4])
g.N=N
def gen(rng):
  while True:
    img=np.zeros((N,N),bool);ok=True
    for _ in range(K):
      for _t in range(500):
        V,r=g.poligono(rng);cx,cy=rng.uniform(r*0.8,N-r*0.8,2);M=g.rasterizar(V,cx,cy)
        if M.sum()<12 or not g.conexo4(M) or (g.dilatar8(M)&img).any(): continue
        img|=M;break
      else: ok=False
    if ok and 0.2<=img.mean()<=0.4: return img
def lines(d):
  ii,jj=np.mgrid[0:N,0:N]
  return {"f":ii,"c":jj,"d":ii-jj,"a":ii+jj}[d].ravel()
def solve(meas,lab,noisy):
  nv=N*N
  edges=[(i*N+j,(i+1)*N+j) for i in range(N-1) for j in range(N)]+[(i*N+j,i*N+j+1) for i in range(N) for j in range(N-1)]
  ne=len(edges)
  R=[];C=[];V=[];lb=[];ub=[];r=0
  nsl=0
  for L,m in zip(lab,meas):
    u=np.unique(L)
    for val,mm in zip(u,m):
      idx=np.where(L==val)[0]
      R+= [r]*len(idx);C+=list(idx);V+=[1]*len(idx)
      lb.append(mm);ub.append(mm);r+=1
  rows_proj=r
  for e,(a,b) in enumerate(edges):
    R+=[r,r,r];C+=[nv+e,a,b];V+=[1,-1,1];lb.append(0);ub.append(np.inf);r+=1
    R+=[r,r,r];C+=[nv+e,a,b];V+=[1,1,-1];lb.append(0);ub.append(np.inf);r+=1
  nt=nv+ne
  cost=np.r_[np.zeros(nv),np.ones(ne)]
  integ=np.r_[np.ones(nv),np.zeros(ne)]
  if noisy:
    # slack variables s+ s- per projection row, cost w
    ns=rows_proj
    R+=list(range(ns))+list(range(ns));C+=list(range(nt,nt+ns))+list(range(nt+ns,nt+2*ns));V+=[1]*ns+[-1]*ns
    cost=np.r_[cost,np.full(2*ns,3.0)];integ=np.r_[integ,np.zeros(2*ns)];nt+=2*ns
  A=coo_matrix((V,(R,C)),shape=(r,nt)).tocsr()
  ubv=np.ones(nt);ubv[nv+ne:]=np.inf
  res=milp(cost,constraints=LinearConstraint(A,lb,ub),integrality=integ,bounds=Bounds(0,ubv),options={"time_limit":100})
  return res.x[:nv].reshape(N,N)>0.5 if res.x is not None else None, time.time()
for s in range(4):
  rng=np.random.default_rng(100+s); img=gen(rng)
  lab=[lines(d) for d in dirs]
  meas=[np.bincount(L-L.min(),weights=img.ravel()).astype(float) for L in lab]
  # remove zero-length bins? bincount over full range fine since all values occur
  if noise>0: meas=[np.round(m+noise*rng.standard_normal(len(m))) for m in meas]
  t=time.time();rec,_=solve(meas,lab,noise>0)
  e=(rec!=img).sum()/img.sum() if rec is not None else None
  # naive
  ii,jj=np.mgrid[0:N,0:N];bp=np.zeros(N*N)
  for L,m in zip(lab,meas):
    cnt=np.bincount(L-L.min()); bp+=m[L-L.min()]/cnt[L-L.min()]
  n=int(img.sum()); thr=np.sort(bp)[::-1][n-1]; nv_=(bp>=thr).reshape(N,N)
  print(s,"err milp",e,"t",round(time.time()-t,1),"naive",(nv_!=img).sum()/img.sum())
