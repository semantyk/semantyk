import sys, time
from pysat.solvers import Solver
L=int(sys.argv[1]); sname=sys.argv[2] if len(sys.argv)>2 else 'cadical195'
M=6
nv=[L]
def new():
    nv[0]+=1; return nv[0]
cl=[]
# general discrepancy encoding
for d in range(1,L+1):
    K=L//d; a=b=c=None
    for k in range(1,K+1):
        x=k*d
        if k%2==1:
            if k==1: c=x
            else:
                cl.append([-b,-x]); cl.append([a,x]); cn=new()
                cl += [[-x,-a,cn],[x,-b,cn],[-cn,x,b],[-cn,-x,a]]; c=cn
        else:
            an=new(); bn=new()
            cl += [[-an,x,c],[an,-x],[an,-c],[-bn,x],[-bn,c],[bn,-x,-c]]; a,b=an,bn
spf=list(range(L+1))
for i in range(2,L+1):
    if spf[i]==i:
        for j in range(i*i,L+1,i):
            if spf[j]==j: spf[j]=i
G={}
for n in range(1,L+1):
    G[n]=[new() for j in range(M)]
    cl.append(G[n][:])
    for i in range(M):
        for j in range(i+1,M): cl.append([-G[n][i],-G[n][j]])
cl.append([G[1][0]])
for n in range(2,L+1):
    p=spf[n]; m=n//p
    if m==1: continue
    for i in range(M):
        for j in range(M):
            cl.append([-G[m][i],-G[p][j],G[n][(i+j)%M]])
for n in range(1,L+1):
    pos=[G[n][j%M] for j in range(-1,M//2-1)]
    cl.append([-n]+pos)
    for v in pos: cl.append([n,-v])
print('vars',nv[0],'clauses',len(cl),flush=True)
s=Solver(name=sname,bootstrap_with=cl)
t=time.time(); r=s.solve(); print('res',r,time.time()-t,flush=True)
if r:
    m=s.get_model()
    seq=[1 if m[i]>0 else -1 for i in range(L)]
    open(f'/tmp/e1/c33e818af/w/q6_{L}.txt','w').write('\n'.join(map(str,seq)))
