import pandas as pd, numpy as np, json
from scipy.stats import norm
from scipy.special import logsumexp
p=pd.read_csv('patrones.csv'); f=pd.read_csv('muestras_campo.csv'); z=pd.read_csv('zona_x.csv')
A,K,sN,sM=1.00343,60.50661,7.76795,0.00479
G=np.exp(np.linspace(np.log(0.3),np.log(20000),20000))
mg=A*G/(G+K)
def post(M,N,useN=True):
    lp=norm.logpdf(M[:,None],mg,sM*mg)+(norm.logpdf(N[:,None],G,sN) if useN else 0)
    w=np.exp(lp-logsumexp(lp,axis=1,keepdims=True)); return w
def summ(w):
    mean=(w*G).sum(1); sd=np.sqrt((w*G**2).sum(1)-mean**2)
    w2=w/G; w2/=w2.sum(1,keepdims=True); cdf=np.cumsum(w2,1)
    med=G[np.argmax(cdf>=0.5,axis=1)]
    return mean,sd,med
# residual check field: N vs posterior given M only
w=post(f.lectura_M.values,f.lectura_N.values,useN=False); mM,sdM,_=summ(w)
o=np.argsort(f.lectura_M.values)
for idx in np.array_split(o,12):
    r=f.lectura_N.values[idx]-mM[idx]; print(round(f.lectura_M.values[idx].mean(),3), round(mM[idx].mean(),1), round(r.mean(),2), round(r.std(),1), round(np.sqrt(sN**2+np.mean(sdM[idx]**2)),1))
w=post(z.lectura_M.values,z.lectura_N.values); mean,sd,med=summ(w)
out={'y':{i:float(round(v,4)) for i,v in zip(z.id,med)},'sd':{i:float(round(max(v,1e-3),4)) for i,v in zip(z.id,sd)},
 'nota':'M sigue Michaelis-Menten M=A c/(c+K) (A=1.0034, K=60.5; Hill n=1.00), error rel 0.47%, sin dato alto calibrado pero el campo con N lo confirma. N sin sesgo con sd~7.8 ug/L. Ajusté por verosimilitud marginal (c latente, prior log-uniforme) con patrones+campo; para zona_x combiné ambas lecturas en la posterior bayesiana; reporto mediana ponderada por 1/c (óptima para error relativo) y sd posterior. M domina abajo, N arriba.'}
json.dump(out,open('resp1.json','w'),indent=0)
for i,a,b,c,d,e in zip(z.id,z.lectura_M,z.lectura_N,med,sd,mean): print(i,a,b,round(c,2),round(d,2),round(e,2))
