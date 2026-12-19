import numpy as np, pandas as pd, json
from scipy.optimize import least_squares
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
L=np.r_[A.L,B.L].astype(float);y=np.r_[A.y,B.y]
X=np.arange(30,151,10.);s=0.005
def M1(p,L,al=None,k=None):
    la,a,lx,kk=p
    return np.exp(la)*L**a*(1+(L/np.exp(lx))**kk)**(-(a-1)/kk)
r=least_squares(lambda p:np.log(M1(p,L)/y)/s,[0.74,1.75,4.08,1.5]);p=r.x
print(p,2*r.cost)
r2=least_squares(lambda q:np.log(M1([q[0],1.75,q[1],q[2]],L)/y)/s,[0.74,4.08,1.5]);print('al=1.75',r2.x,np.exp(r2.x[1]),2*r2.cost)
# bootstrap via residual resampling with param noise
rng=np.random.default_rng(0);preds=[]
f0=M1(p,L)
for i in range(300):
    yb=f0*np.exp(rng.normal(0,s,len(L)))
    rb=least_squares(lambda q:np.log(M1(q,L)/yb)/s,p);preds.append(M1(rb.x,X))
preds=np.array(preds);print('rel sd %',np.round(preds.std(0)/preds.mean(0)*100,2))
pred=M1(p,X);print(np.round(pred,1))
json.dump({'y':{str(int(x)):round(float(v),2) for x,v in zip(X,pred)},
 'nota':'Las fuentes no se contradicen: cada una vale en su terreno. A muestra y~L^1.75 (L pequeno) y B y~44.5 L (L grande); el desacuerdo es extrapolar una ley fuera de su frontera. Reconcilie con una forma de cruce y=a L^alfa (1+(L/xi)^k)^(-(alfa-1)/k), ajustada conjuntamente a A y B (alfa=1.75, xi~59, k~1.5, chi2 33/26 gl), que recupera A y B dentro del 0.5% y predice la zona intermedia donde ocurre el cruce.'},open('resp1.json','w'),ensure_ascii=False)
print(len(json.load(open('resp1.json'))['nota']))
