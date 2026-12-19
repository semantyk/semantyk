import numpy as np, pandas as pd
from scipy.optimize import minimize, linprog
from scipy.linalg import null_space
d1=pd.read_csv('estudio1_diseno.csv'); d2=pd.read_csv('estudio2_diseno.csv')
r1=pd.read_csv('estudio1_resultados_por_edad.csv'); r2=pd.read_csv('estudio2_resultados_por_severidad.csv')
pop=pd.read_csv('poblaciones_objetivo.csv')
ages=['joven','media','mayor']; sevs=['leve','grave']
cells=[(a,s) for a in ages for s in sevs]
def system(t):
    A=[];b=[];N=[]
    for a in ages:
        row=[d1[(d1.edad==ca)&(d1.severidad==cs)&(d1.tratamiento==t)].n.item() if ca==a else 0 for ca,cs in cells]
        rr=r1[(r1.edad==a)&(r1.tratamiento==t)]
        assert rr.n.item()==sum(row)
        A.append(row);b.append(rr.recuperados.item());N.append(rr.n.item())
    for s in sevs:
        row=[d2[(d2.edad==ca)&(d2.severidad==cs)&(d2.tratamiento==t)].n.item() if cs==s else 0 for ca,cs in cells]
        rr=r2[(r2.severidad==s)&(r2.tratamiento==t)]
        assert rr.n.item()==sum(row)
        A.append(row);b.append(rr.recuperados.item());N.append(rr.n.item())
    return np.array(A,float),np.array(b,float),np.array(N,float)
res={}
for t in [0,1]:
    A,b,N=system(t)
    print('arm',t,'rank',np.linalg.matrix_rank(A))
    ns=null_space(A); print('null',ns.ravel().round(3))
    p0=np.linalg.lstsq(A,b,rcond=None)[0]
    print('minnorm',p0.round(4))
    # range along null within [0,1]
    v=ns[:,0]
    lo=max(((0-p0)/v)[v>0].max(),((1-p0)/v)[v<0].max()); hi=min(((1-p0)/v)[v>0].min(),((0-p0)/v)[v<0].min())
    print('lambda range',lo,hi); print('p at lo',(p0+lo*v).round(3)); print('p at hi',(p0+hi*v).round(3))
    def nll(p):
        m=A@p; return -(b*np.log(m)+(N-b)*np.log(N-m)).sum()
    # additive linear
    X=np.array([[1,a=='media',a=='mayor',s=='grave'] for a,s in cells],float)
    for name,f in [('lin',lambda th:X@th),('logit',lambda th:1/(1+np.exp(-X@th)))]:
        th0=np.array([0.4,0,0,0]) if name=='lin' else np.zeros(4)
        o=minimize(lambda th: nll(np.clip(f(th),1e-6,1-1e-6)),th0,method='Nelder-Mead',options={'maxiter':20000,'xatol':1e-10,'fatol':1e-10})
        p=f(o.x); print(name,'p',p.round(4),'resid',(A@p-b).round(1),'dev',2*(o.fun-0))
        res[(name,t)]=p
    res[('saturated_lo',t)]=p0+lo*v; res[('saturated_hi',t)]=p0+hi*v
np.save('w/res.npy',res,allow_pickle=True)
