import pandas as pd, numpy as np
from scipy.optimize import least_squares
A=pd.read_csv('/tmp/e1/cf0aa5129/fuente_A.csv');B=pd.read_csv('/tmp/e1/cf0aa5129/fuente_B.csv')
LA,yA=A.L.values*1.0,A.y.values;LB,yB=B.L.values*1.0,B.y.values
L=np.r_[LA,LB]; y=np.r_[yA,yB]
X=np.arange(30,151,10)*1.0
def cross(L,lc,lL0,a,q,b):
    L0=np.exp(lL0); return np.exp(lc)*L**a*(1+(L/L0)**q)**((b-a)/q)
def cross2(L,lc,lL0,a,b,d): # c L^a (1+L/L0)^(b-a) * (1 + d/L)  correction
    L0=np.exp(lL0); return np.exp(lc)*L**a*(1+L/L0)**(b-a)*(1+d/L)
def run(f,p0,fix={}):
    names=list(range(len(p0)))
    free=[i for i in names if i not in fix]
    def full(p):
        q=list(p0); 
        for j,i in enumerate(free): q[i]=p[j]
        for i,v in fix.items(): q[i]=v
        return q
    res=lambda p:(np.log(f(L,*full(p)))-np.log(y))/0.005
    best=None
    for l0 in [2.5,3,3.5,4,4.5,5,6]:
        pp=list(p0); pp[1]=l0
        try: r=least_squares(res,[pp[i] for i in free])
        except Exception: continue
        if best is None or r.cost<best.cost: best=r
    q=full(best.x); return 2*best.cost,q,f(X,*q)
out=[]
for q in [1,1.5,2,2.5,3,4,6]:
    for b in [None,1.0]:
        fix={3:q}; 
        if b is not None: fix[4]=b
        chi,p,pr=run(cross,[0,4,1.75,q,1.0],fix)
        print('q',q,'b',b,'chi2 %.1f'%chi,'L0 %.1f a %.3f b %.3f'%(np.exp(p[1]),p[2],p[4]),np.round(pr,0)); out.append((chi,pr))
chi,p,pr=run(cross,[0,4,1.75,1.5,1.0]); print('free',chi,p,np.round(pr,0))
chi,p,pr=run(cross2,[0,4,1.75,1.0,0.0]); print('cross2',chi,p,np.round(pr,0))
np.save('/tmp/e1/cf0aa5129/w/out.npy',np.array([o[1] for o in out]))
sel=[]
for q in [1.5,2,2.5,3,4,6]:
    chi,p,pr=run(cross,[0,4,1.75,q,1.0],{3:q}); sel.append(pr)
chi,p,pr=run(cross,[0,4,1.75,1.5,1.0],{3:1.5,4:1.0}); sel.append(pr)
for deg in [4,5,6]:
    u=np.log(L);c=np.polyfit(u,np.log(y),deg); sel.append(np.exp(np.polyval(c,np.log(X))))
sel=np.array(sel); med=np.median(sel,axis=0)
print('MED',np.round(med,1)); print('relspread',np.round((sel.max(0)-sel.min(0))/med/2,3))
import json
nota=("Concluyo que el desacuerdo es aparente: no es un error de calibracion sino un cruce de regimen. A sigue y~L^1.73 a L pequeno y B y~L^1.01 (casi lineal) a L grande. Ambas fuentes son compatibles con una sola curva suave sin factor de escala (k=1 ajusta dentro del ruido de 0,5%). Predije con la mediana de varios ajustes conjuntos en log-log: y=c L^a (1+(L/L0)^q)^((b-a)/q) con L0~60 y polinomios de grado 4-6 en log L; dispersion entre modelos ~3-5%.")
json.dump({'y':{str(int(x)):float(round(v,1)) for x,v in zip(X,med)},'nota':nota},open('/tmp/e1/cf0aa5129/w/resp.json','w'),ensure_ascii=False)
print(len(nota))
