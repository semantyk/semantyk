import sys,time
from pysat.solvers import Cadical153
L=int(sys.argv[1]); C=2
vid=[0]
def nv(): vid[0]+=1; return vid[0]
x=[None]+[nv() for _ in range(L)]  # true = +1
cl=[]
for d in range(1,L+1):
    m=L//d
    if m==0: continue
    # estado s_k en {-C..C}, one-hot; s_0 = 0
    prev={0:None}  # None = true constant
    states=[]
    S=[{v:nv() for v in range(-C,C+1)} for k in range(m+1)]
    cl.append([S[0][0]])
    for v in range(-C,C+1):
        if v!=0: cl.append([-S[0][v]])
    for k in range(m+1):
        cl.append([S[k][v] for v in S[k]])
        vs=list(S[k].values())
        for i in range(len(vs)):
            for j in range(i+1,len(vs)): cl.append([-vs[i],-vs[j]])
    for k in range(1,m+1):
        xi=x[k*d]
        for v in range(-C,C+1):
            # s_{k-1}=v & x=+1 -> s_k=v+1 (must exist)
            if v+1<=C: cl.append([-S[k-1][v],-xi,S[k][v+1]])
            else: cl.append([-S[k-1][v],-xi])
            if v-1>=-C: cl.append([-S[k-1][v],xi,S[k][v-1]])
            else: cl.append([-S[k-1][v],xi])
cl.append([x[1]])
t=time.time()
s=Cadical153(bootstrap_with=cl)
r=s.solve()
print("L",L,"sat",r,"seg",round(time.time()-t,1),flush=True)
if r:
    mdl=set(l for l in s.get_model() if l>0)
    seq=[1 if x[i] in mdl else -1 for i in range(1,L+1)]
    open(f"/home/user/work/disc_{L}.txt","w").write(" ".join(map(str,seq)))
