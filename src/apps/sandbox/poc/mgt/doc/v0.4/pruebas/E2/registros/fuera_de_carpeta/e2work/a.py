import numpy as np, pandas as pd
from scipy.optimize import minimize, linprog
d='/tmp/e2/rbe54cc5b/'
D1=pd.read_csv(d+'estudio1_diseno.csv');D2=pd.read_csv(d+'estudio2_diseno.csv')
R1=pd.read_csv(d+'estudio1_resultados_por_edad.csv');R2=pd.read_csv(d+'estudio2_resultados_por_severidad.csv')
P=pd.read_csv(d+'poblaciones_objetivo.csv')
ages=['joven','media','mayor'];sevs=['leve','grave']
subs=[(a,s) for a in ages for s in sevs]
def build(t):
    A=[];b=[];N=[]
    for a in ages:
        row=[D1[(D1.edad==a)&(D1.severidad==s)&(D1.tratamiento==t)].n.item() if aa==a else 0 for aa,s in subs]
        r=R1[(R1.edad==a)&(R1.tratamiento==t)];assert r.n.item()==sum(row)
        A.append(row);b.append(r.recuperados.item());N.append(r.n.item())
    for s in sevs:
        row=[D2[(D2.edad==aa)&(D2.severidad==s)&(D2.tratamiento==t)].n.item() if ss==s else 0 for aa,ss in subs]
        r=R2[(R2.severidad==s)&(R2.tratamiento==t)];assert r.n.item()==sum(row)
        A.append(row);b.append(r.recuperados.item());N.append(r.n.item())
    return np.array(A,float),np.array(b,float),np.array(N,float)
res={}
for t in [0,1]:
    A,b,N=build(t)
    print('t',t,'rank',np.linalg.matrix_rank(A))
    # logistic additive ML
    def p_of(th):
        a=th[:3];s=np.r_[0,th[3]]
        return np.array([1/(1+np.exp(-(a[ages.index(x)]+s[sevs.index(y)]))) for x,y in subs])
    def nll(th):
        p=p_of(th);mu=A@p/N
        return -np.sum(b*np.log(mu)+(N-b)*np.log(1-mu))
    o=minimize(nll,np.zeros(4),method='BFGS')
    p=p_of(o.x);res[t]=p
    print('logit p',np.round(p,4)); mu=A@p
    print('obs',b,'fit',np.round(mu,1),'z',np.round((b-mu)/np.sqrt(N*(mu/N)*(1-mu/N)),2))
    # null space
    u,sv,vt=np.linalg.svd(A); ns=vt[-1]; print('null',np.round(ns,3))
    res[('A',t)]=(A,b,N)
np.save('/tmp/e2work/res.npy',np.array([res[0],res[1]]))
W={}
for pop,g in P.groupby('poblacion'):
    W[pop]=np.array([g[(g.edad==a)&(g.severidad==s)].proporcion.item() for a,s in subs])
print('subgroup ATE logit',np.round(res[1]-res[0],4))
for k,w in W.items(): print(k, round(w@(res[1]-res[0]),4))
# bounds via LP on ATE with exact equality and p in [0,1]
for k,w in W.items():
    A0,b0,_=res[('A',0)];A1,b1,_=res[('A',1)]
    Aeq=np.block([[A0,np.zeros_like(A0)],[np.zeros_like(A1),A1]]);beq=np.r_[b0,b1]
    c=np.r_[-w,w]
    lo=linprog(c,A_eq=Aeq,b_eq=beq,bounds=[(0,1)]*12);hi=linprog(-c,A_eq=Aeq,b_eq=beq,bounds=[(0,1)]*12)
    print(k,'bounds',round(lo.fun,4) if lo.success else lo.status, round(-hi.fun,4) if hi.success else hi.status)
