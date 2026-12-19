import pandas as pd, numpy as np, json, sys
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv'); al=pd.read_csv('alertas.csv')
sites=sorted(set(A.sitio)|set(B.sitio)); sid={s:i for i,s in enumerate(sites)}
Z=np.concatenate([np.load(f) for f in sys.argv[2:]])
C=np.exp(Z)
print(Z.shape)
ai=np.array([sid[s] for s in al.sitio]); am=al.mes.values-1
pos=C[:,ai,am]>0.03   # samples x 150
p=pos.mean(0)
order=np.argsort(-p)
best=None
for k in range(0,151):
    sel=np.zeros(150,bool); sel[order[:k]]=True
    tp=(pos&sel).sum(1); fp=(~pos&sel).sum(1); fn=(pos&~sel).sum(1)
    f1=np.where(2*tp+fp+fn>0,2*tp/np.maximum(2*tp+fp+fn,1),1.0).mean()
    if best is None or f1>best[0]: best=(f1,k)
print('expected F1',best, 'p at cut',p[order[best[1]-1]], 'n p>0.5',(p>0.5).sum())
sel=np.zeros(150,bool); sel[order[:best[1]]]=True
print('uncertain', np.sort(p[(p>0.1)&(p<0.9)]).round(2))
alertas=[{"sitio":s,"mes":int(m),"alerta":bool(x)} for s,m,x in zip(al.sitio,al.mes,sel)]
medias=[];errs=[]
for s in sites:
    for y in (1,2):
        M=C[:,sid[s],(y-1)*12:y*12].mean(1)
        # minimize E|m-M|/M : weighted median weights 1/M
        o=np.argsort(M); w=1/M[o]; cw=np.cumsum(w)/w.sum()
        m=M[o][np.searchsorted(cw,0.5)]
        errs.append(np.mean(np.abs(m-M)/M))
        medias.append({"sitio":s,"anio":y,"media_mg_L":float(round(m,6))})
print('expected mean rel err',np.mean(errs))
print('expected q approx',0.5*best[0]+0.5*(1-np.mean(errs)))
json.dump({"alertas":alertas,"medias":medias},open(sys.argv[1],'w'))
for d in medias: print(d['sitio'],d['anio'],d['media_mg_L'])
