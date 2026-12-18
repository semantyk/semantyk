import pandas as pd, numpy as np
from scipy.optimize import minimize
def load(f):
    x=pd.read_csv(f); return set(frozenset(t) for t in zip(x.u,x.v))
E1=load('vista_1.csv');E2=load('vista_2.csv');C=load('candidatos.csv')
nodes=sorted(set().union(*E1,*E2,*C)); idx={n:i for i,n in enumerate(nodes)}; N=len(nodes)
def adj(E):
    A=np.zeros((N,N))
    for e in E: u,v=[idx[x] for x in e]; A[u,v]=A[v,u]=1
    return A
A1=adj(E1);A2=adj(E2)
z=np.load('z.npy');K=z.max()+1;sz=np.bincount(z)
bk=np.load('blk.npz'); p1=float(bk['p1']);p2=float(bk['p2']);f=float(bk['f'])
R=np.zeros((K,K))
for r,a,b in zip(bk['rho'],bk['iu0'],bk['iu1']): R[a,b]=R[b,a]=r
R=np.clip(R,1e-4,0.95)
M11=A1@A1;M22=A2@A2;M12=A1@A2+A2@A1
d1=A1.sum(1);d2=A2.sum(1)
w1=1/np.log(np.maximum(d1,2));w2=1/np.log(np.maximum(d2,2))
AA1=(A1*w1)@A1; AA2=(A2*w2)@A2
def F(U,V):
    U=np.array(U);V=np.array(V)
    c11=M11[U,V];c22=M22[U,V];c12=M12[U,V]
    du1=d1[U]-A1[U,V];dv1=d1[V]-A1[U,V];du2=d2[U]-A2[U,V];dv2=d2[V]-A2[U,V]
    lr=np.log(R[z[U],z[V]])
    cols=[lr,lr**2,np.log1p(c11),np.log1p(c22),np.log1p(c12),np.log1p(AA1[U,V]),np.log1p(AA2[U,V]),
          np.log1p(du1)+np.log1p(dv1),np.log1p(du2)+np.log1p(dv2),np.log1p(du1)*np.log1p(dv1),
          (c11>0)*1.,(c22>0)*1.,(c22>1)*1.,(c12>0)*1.,(c12>2)*1.,(z[U]==z[V])*1.,(z[U]==z[V])*np.log1p(c22),(z[U]==z[V])*np.log1p(c11)]+[(np.minimum(c22,7)==j)*1. for j in range(8)]
    return np.column_stack(cols),c22
def fitlr(X,y,l2=1.0):
    mu=X.mean(0);sd=X.std(0)+1e-9;Z=np.column_stack([(X-mu)/sd,np.ones(len(X))])
    def obj(w):
        s=Z@w;l=(np.logaddexp(0,-s)*y+np.logaddexp(0,s)*(1-y)).sum()+l2*(w[:-1]**2).sum()
        p=1/(1+np.exp(-s));return l,Z.T@(p-y)+np.r_[2*l2*w[:-1],0]
    w=minimize(obj,np.zeros(Z.shape[1]),jac=True,method='L-BFGS-B').x
    return lambda X:np.column_stack([(X-mu)/sd,np.ones(len(X))])@w
rng=np.random.default_rng(1)
P=[tuple(idx[x] for x in e) for e in E1]
obs=E1|E2
neg=[]
while len(neg)<30000:
    u,v=rng.integers(0,N,2)
    if u!=v and frozenset((nodes[u],nodes[v])) not in obs and frozenset((nodes[u],nodes[v])) not in C: neg.append((u,v))
XP,cP=F(*zip(*P)); XR,cR=F(*zip(*neg))
cand=pd.read_csv('candidatos.csv'); CU=[idx[x] for x in cand.u]; CV=[idx[x] for x in cand.v]
XC,cC=F(CU,CV)
typ=np.array(['E1' if frozenset(e) in E1 else ('E2' if frozenset(e) in E2 else 'N') for e in zip(cand.u,cand.v)])
T=1330/p1; Npairs=N*(N-1)/2; pi=T/Npairs
res={}
# E2only model: positives all true, negatives uniform random
y=np.r_[np.ones(len(XP)),np.zeros(len(XR))]; X=np.vstack([XP,XR])
# CV check
fold=rng.integers(0,5,len(y)); s=np.zeros(len(y))
for k in range(5):
    m=fold!=k; s[~m]=fitlr(X[m],y[m])(X[~m])
sp=s[y==1];sn=s[y==0]; print('AUC true vs random', (sp[:,None]>sn[None,rng.integers(0,len(sn),3000)]).mean())
sc=fitlr(X,y)
sC=sc(XC); ratio=np.exp(sC)*len(XR)/len(XP)   # f_T/f_R
oddsE2=pi*ratio*(1-p1)*p2/((1-pi)*f)
pE2=oddsE2/(1+oddsE2)
mE2=typ=='E2'; print('sum post E2only',pE2[mE2].sum(),'of',mE2.sum())

ci=(z[np.array(CU)]==z[np.array(CV)])
print('E2 post intra',pE2[mE2&ci].sum(),(mE2&ci).sum(),'inter',pE2[mE2&~ci].sum(),(mE2&~ci).sum())
ratioN=np.exp(sC)*len(XR)/len(XP)
mN=typ=='N'; cc=np.minimum(cC,7).astype(int)
fT=np.bincount(np.minimum(cP,7).astype(int),minlength=8)/len(cP)
fR=np.bincount(np.minimum(cR,7).astype(int),minlength=8)/len(cR)
h=np.bincount(cc[mN],minlength=8).astype(float)
for Tm0 in [30,80,140]:
  Tm=Tm0
  for it in range(200):
    Dg=np.maximum(h-Tm*fT,0.5)
    odds=Tm*ratioN*fR[cc]/Dg[cc]
    pN=odds/(1+odds); Tnew=pN[mN].sum()
    if abs(Tnew-Tm)<1e-3: break
    Tm=0.5*Tm+0.5*Tnew
  print('start',Tm0,'Tm',Tm,'intra',pN[mN&ci].sum(),'inter',pN[mN&~ci].sum())
np.savez('post2.npz',pE2=pE2,pN=pN,typ=typ,ci=ci)
