import pandas as pd, numpy as np, json
exec(open('b.py').read().split("pd.set_option")[0])
d['s']=d.sdA/d.A
def X(R,I): return np.column_stack([np.ones(len(R)),R,I])
tau=0.012
def fit(df):
    W=1/np.sqrt(df.s.values**2+tau**2); y=np.log(df.A.values/df.e.values)
    Xm=X(df.frac_rural.values,df.ingreso_mediano.values)
    b,*_=np.linalg.lstsq(Xm*W[:,None],y*W,rcond=None)
    cov=np.linalg.inv((Xm*W[:,None]**2).T@Xm)
    return b,cov
# bias check: fit on padron only, standardized residual of h obs
bp,_=fit(d[d.src=='p']); dh=d[d.src=='h']
res=np.log(dh.A/dh.e)-X(dh.frac_rural.values,dh.ingreso_mediano.values)@bp
print('h vs padron-model: weighted mean log resid',np.average(res,weights=1/dh.s**2).round(4),'z rms',np.sqrt(np.mean((res/dh.s)**2)).round(3))
bh,_=fit(dh); print('bp',bp.round(4),'bh',bh.round(4))
b,cov=fit(d); print('b',b.round(4))
z=pd.read_csv('zona_x.csv').id
Y={};S={}
for g in z:
    R=r.frac_rural[g];I=r.ingreso_mediano[g];e=r.e[g]
    x=X(np.array([R]),np.array([I]))[0]
    lf=x@b; vf=x@cov@x+tau**2
    Am=e*np.exp(lf); sAm=Am*np.sqrt(vf)
    if not np.isnan(r.p[g]):
        sp=0.02*r.p[g]; w=1/sp**2; wm=1/sAm**2
        A=(r.p[g]*w+Am*wm)/(w+wm); sA=1/np.sqrt(w+wm); src='p+m'
    else: A,sA,src=Am,sAm,'m'
    y=e+A; sd=np.sqrt(sA**2+(0.004*e)**2)
    Y[g]=float(round(y));S[g]=float(round(sd))
    print(g,src,int(e),int(Am),None if np.isnan(r.p[g]) else int(r.p[g]),int(A),int(y),int(sd),round(sd/y*100,2))
nota="Hogares = establecimientos + productores de autoconsumo. Modelé A/E (autoconsumo sobre ocupados de establecimientos) como log(A/E)=a+b*rural+c*ingreso, ajustado por MCP con A observado en padrón (12) y en hogares-establecimientos (25); LOO en padrón ~2% (nivel del ruido). Predicción = E + A, donde en regiones con padrón combino padrón y modelo por precisión. sd = parámetros + residuo + error de E."
json.dump({'y':Y,'sd':S,'nota':nota},open('resp.json','w'),ensure_ascii=False)
