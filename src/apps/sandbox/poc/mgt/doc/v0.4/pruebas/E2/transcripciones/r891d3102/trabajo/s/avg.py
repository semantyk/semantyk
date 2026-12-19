import numpy as np,pandas as pd,json,sys
z=pd.read_csv('zona_x.csv',dtype=str);keys=list(z.x)
out=np.load('s/out.npy',allow_pickle=True).item();R=np.load('s/boot.npy',allow_pickle=True).item()
ks=[k for k in R if k!='K+x+x^n']
a=np.array([out[k]['aicc'] for k in ks]);w=np.exp(-(a-a.min())/2);w/=w.sum()
print(dict(zip(ks,np.round(w,3))))
L=np.array([np.log(R[k]) for k in ks])  # m x B x 15
mu_k=L.mean(1);var_k=L.var(1)
mu=(w[:,None]*mu_k).sum(0)
var=(w[:,None]*(var_k+(mu_k-mu)**2)).sum(0)
ym=np.exp(mu);sd=ym*np.sqrt(var+0.01**2)
print(np.round(ym,4));print(np.round(sd/ym,3))
json.dump({"y":dict(zip(keys,map(float,ym))),"sd":dict(zip(keys,map(float,sd))),
 "nota":"Promedio ponderado por AICc de varias familias que reproducen ambos regímenes al nivel del ruido (1.5%): x^a/(1+(x/K)^b)^c y casos anidados, MM por inhibición tipo Hill y Hill por Hill-inh. Haldane descartado (asíntota -1 vs -1.6 medida). sd = bootstrap paramétrico dentro de cada familia + dispersión entre familias (log)."},open(sys.argv[1],'w'),ensure_ascii=False)
