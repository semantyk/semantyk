import numpy as np,pandas as pd,json
from scipy.integrate import solve_ivp
ic=json.load(open('condiciones_iniciales.json'))['experimento3']
tp=pd.read_csv('tiempos_prediccion.csv');tt=tp.t.values
def sim(c,x0,v0):
    g=lambda x:sum(c[i]*x**i for i in range(len(c)))
    r=solve_ivp(lambda _,y:[y[1],g(y[0])],(0,tt[-1]),[x0,v0],t_eval=tt,rtol=1e-10,atol=1e-12,method='DOP853')
    return r.y
rng=np.random.default_rng(0);preds=[];main={}
for deg in [3,4,5]:
    p=np.load(f'fit_{deg}_0.npy');cov=np.load(f'cov_{deg}_0.npy');nc=deg+1
    main[deg]=sim(p[:nc],ic['x0'],ic['v0'])
    for k in range(60):
        q=rng.multivariate_normal(p,cov);preds.append(sim(q[:nc],ic['x0'],ic['v0']))
P=np.array(preds);y=main[3]
print('x range exp3',y[0].min(),y[0].max(),'v',y[1].min(),y[1].max())
for d in [4,5]: print(d,np.abs(main[d]-y).max(axis=1))
sd=np.maximum(P.std(axis=0),np.abs(main[5]-y))+np.array([[0.005],[0.005]])
print('sd max',sd.max(axis=1))
out={'y':{},'sd':{}}
for i,id_ in enumerate(tp.id.values):
    out['y'][f'x:{id_}']=float(y[0,i]);out['y'][f'v:{id_}']=float(y[1,i])
    out['sd'][f'x:{id_}']=float(sd[0,i]);out['sd'][f'v:{id_}']=float(sd[1,i])
out['nota']="Sistema conservativo tipo potencial: dv/dt=g(x)≈-1.141x-1.294x²-0.567x³ (sin dependencia en v). Cantidad conservada C=v²/2+V(x), V≈0.571x²+0.431x³+0.142x⁴. Ajuste conjunto por disparo: exp1 (x, CI conocida) y exp2 (v, CI estimada x0≈-0.933, v0≈-1.111). Exp3 integrado con DOP853; sd de muestreo de parámetros y grados 3-5."
json.dump(out,open('resp.json','w'),ensure_ascii=False)
E=lambda x,v:v**2/2+0.571*x**2+0.431*x**3+0.142*x**4
print('E3',E(ic['x0'],ic['v0']),'E2',E(-0.9331,-1.1114),'E1',E(-0.29513,0.439987))
