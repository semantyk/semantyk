import numpy as np, pandas as pd, pickle
from scipy.optimize import minimize
from scipy.stats import norm
exec(open('/tmp/e2s/a.py').read().split('res={}')[0])
links={'logit':lambda e:1/(1+np.exp(-e)),'ident':lambda e:e,'log':lambda e:np.exp(e),'probit':norm.cdf,'cloglog':lambda e:1-np.exp(-np.exp(e))}
x0s={'logit':np.zeros(4),'ident':np.array([.4,0,0,0]),'log':np.array([-1,0,0,0]),'probit':np.zeros(4),'cloglog':np.array([-1,0,0,0])}
X=np.array([[1,a=='media',a=='mayor',s=='grave'] for a,s in cells],float)
pop=pd.read_csv(D+'poblaciones_objetivo.csv')
W=pop.pivot_table(index='poblacion',columns=['edad','severidad'],values='proporcion')
Wm=np.array([[W.loc[P,(a,s)] for a,s in cells] for P in W.index])
out={}
for t in [0,1]:
    A=[];b=[];N=[]
    for a in ages:
        A.append([n(d1,a,s,t) if aa==a else 0 for aa,s in cells]); row=r1[(r1.edad==a)&(r1.tratamiento==t)]; b.append(row.recuperados.item()); N.append(row.n.item())
    for s in sevs:
        A.append([n(d2,a,ss,t) if ss==s else 0 for a,ss in cells]); row=r2[(r2.severidad==s)&(r2.tratamiento==t)]; b.append(row.recuperados.item()); N.append(row.n.item())
    A=np.array(A,float);b=np.array(b,float);N=np.array(N,float)
    def ll(m): m=np.clip(m,1e-12,1-1e-12); return (b*np.log(m)+(N-b)*np.log(1-m)).sum()
    llsat=ll(b/N)  # saturated over groups (not attainable exactly but bound)
    for L,f in links.items():
        nll=lambda be:-ll(A@np.clip(f(X@be),1e-9,1-1e-9)/N)
        o=minimize(nll,x0s[L],method='Nelder-Mead',options={'xatol':1e-11,'fatol':1e-11,'maxiter':40000})
        o=minimize(nll,o.x,method='BFGS')
        p=f(X@o.x); out[(t,L)]=p
        print(t,L,'dev',round(2*(llsat+o.fun),3),np.round(p,4))
for L in links:
    print(L,np.round(Wm@(out[(1,L)]-out[(0,L)]),4))
pickle.dump(out,open('/tmp/e2s/out.pkl','wb'))
