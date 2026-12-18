import numpy as np, pandas as pd, json
from scipy.optimize import minimize
d1=pd.read_csv('estudio1_diseno.csv'); d2=pd.read_csv('estudio2_diseno.csv')
r1=pd.read_csv('estudio1_resultados_por_edad.csv'); r2=pd.read_csv('estudio2_resultados_por_severidad.csv')
pop=pd.read_csv('poblaciones_objetivo.csv')
ages=['joven','media','mayor']; sevs=['leve','grave']
cells=[(a,s) for a in ages for s in sevs]
def n(d,a,s,t): return d[(d.edad==a)&(d.severidad==s)&(d.tratamiento==t)].n.iloc[0]
res={}
for t in [0,1]:
    obs=[]  # (weights vector over cells, N, R)
    for a in ages:
        w=np.array([n(d1,a,s,t) if aa==a else 0 for (aa,s) in cells],float)
        row=r1[(r1.edad==a)&(r1.tratamiento==t)].iloc[0]; assert row.n==w.sum()
        obs.append((w,row.n,row.recuperados))
    for s in sevs:
        w=np.array([n(d2,aa,s,t) if ss==s else 0 for (aa,ss) in cells],float)
        row=r2[(r2.severidad==s)&(r2.tratamiento==t)].iloc[0]; assert row.n==w.sum()
        obs.append((w,row.n,row.recuperados))
    def p_of(th):
        # additive logit: mu + age + sev
        mu,a2,a3,s2=th[:4]; inter=th[4:] if len(th)>4 else np.zeros(2)
        L=[]
        for (a,s) in cells:
            v=mu+{'joven':0,'media':a2,'mayor':a3}[a]+{'leve':0,'grave':s2}[s]
            L.append(v)
        return 1/(1+np.exp(-np.array(L)))
    def nll(th):
        p=p_of(th); ll=0
        for w,N,R in obs:
            q=w@p/N; ll+=R*np.log(q)+(N-R)*np.log(1-q)
        return -ll
    o=minimize(nll,np.zeros(4),method='BFGS')
    p=p_of(o.x); res[t]=p
    print('t',t,'nll',o.fun,'p',np.round(p,4))
    for w,N,R in obs: print('  obs',R/N,'fit',w@p/N)
    # null space of linear constraints
    A=np.array([w for w,_,_ in obs]); 
    u,sv,vt=np.linalg.svd(A); print('  sing',np.round(sv,2)); res[('null',t)]=vt[-1]
np.save('fit.npy',np.array([res[0],res[1]]))
tau=res[1]-res[0]; print('tau',np.round(tau,4))
for P,g in pop.groupby('poblacion'):
    w=np.array([g[(g.edad==a)&(g.severidad==s)].proporcion.iloc[0] for a,s in cells])
    print(P, round(w@tau,4), 'null1', round(w@res[('null',1)],3),'null0',round(w@res[('null',0)],3))
print('null1',np.round(res[('null',1)],3)); print('null0',np.round(res[('null',0)],3))
