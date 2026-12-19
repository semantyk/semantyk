import numpy as np, pandas as pd
from scipy.optimize import minimize, linprog
D='/tmp/e2/r0a672308/'
d1=pd.read_csv(D+'estudio1_diseno.csv'); d2=pd.read_csv(D+'estudio2_diseno.csv')
r1=pd.read_csv(D+'estudio1_resultados_por_edad.csv'); r2=pd.read_csv(D+'estudio2_resultados_por_severidad.csv')
pop=pd.read_csv(D+'poblaciones_objetivo.csv')
ages=['joven','media','mayor']; sevs=['leve','grave']
cells=[(a,s) for a in ages for s in sevs]
def n(d,a,s,t): return d[(d.edad==a)&(d.severidad==s)&(d.tratamiento==t)].n.item()
res={}
for t in [0,1]:
    A=[];b=[];N=[]
    for a in ages:
        A.append([n(d1,a,s,t) if aa==a else 0 for aa,s in cells]); row=r1[(r1.edad==a)&(r1.tratamiento==t)]; b.append(row.recuperados.item()); N.append(row.n.item())
    for s in sevs:
        A.append([n(d2,a,ss,t) if ss==s else 0 for a,ss in cells]); row=r2[(r2.severidad==s)&(r2.tratamiento==t)]; b.append(row.recuperados.item()); N.append(row.n.item())
    A=np.array(A,float);b=np.array(b,float);N=np.array(N,float)
    assert np.allclose(A.sum(1),N)
    print('t',t,'rank',np.linalg.matrix_rank(A))
    # additive logit fit, binomial likelihood on aggregated groups
    X=np.array([[1,a=='media',a=='mayor',s=='grave'] for a,s in cells],float)
    def nll(beta,link):
        eta=X@beta
        p=1/(1+np.exp(-eta)) if link=='logit' else eta
        p=np.clip(p,1e-9,1-1e-9)
        m=A@p/N
        return -(b*np.log(m)+(N-b)*np.log(1-m)).sum()
    for link,x0 in [('logit',np.zeros(4)),('ident',np.array([.4,0,0,0]))]:
        o=minimize(nll,x0,args=(link,),method='Nelder-Mead',options={'xatol':1e-10,'fatol':1e-10,'maxiter':20000})
        eta=X@o.x; p=1/(1+np.exp(-eta)) if link=='logit' else eta
        res[(t,link)]=p
        print(link,np.round(p,4),'resid',np.round(A@p-b,1))
    # exact solution family: least norm + null space
    p0=np.linalg.lstsq(A,b,rcond=None)[0]; ns=np.linalg.svd(A)[2][-1]
    res[(t,'p0')]=p0;res[(t,'ns')]=ns
    print('p0',np.round(p0,4),'ns',np.round(ns,3))
    # range of lambda with p in[0,1]
    lo=-np.inf;hi=np.inf
    for i in range(6):
        if abs(ns[i])>1e-12:
            l1=(0-p0[i])/ns[i];l2=(1-p0[i])/ns[i]
            lo=max(lo,min(l1,l2));hi=min(hi,max(l1,l2))
    print('lambda range',lo,hi)
    res[(t,'rng')]=(lo,hi)
import pickle;pickle.dump(res,open('/tmp/e2s/res.pkl','wb'))
W=pop.pivot_table(index='poblacion',columns=['edad','severidad'],values='proporcion')
Wm=np.array([[W.loc[P,(a,s)] for a,s in cells] for P in W.index])
for link in ['logit','ident']:
    tau=res[(1,link)]-res[(0,link)]
    print(link,'tau cells',np.round(tau,4))
    print(dict(zip(W.index,np.round(Wm@tau,4))))
