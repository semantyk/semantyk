import numpy as np, pandas as pd, json, glob, sys
fs=sorted(glob.glob('samp_1*.npy')); X=np.concatenate([np.load(f) for f in fs]); print(X.shape, fs)
C=np.exp(X)
sites=[f"S{i:02d}" for i in range(1,31)]
al=pd.read_csv('alertas.csv')
# means: weighted median w=1/M minimizing E|m-M|/M
med=[]
for i,s in enumerate(sites):
    for y in [1,2]:
        Mv=C[:,i,(y-1)*12:y*12].mean(1)
        o=np.argsort(Mv); w=1/Mv[o]; cw=np.cumsum(w)/w.sum()
        m=Mv[o][np.searchsorted(cw,0.5)]
        exp_err=np.mean(np.abs(m-Mv)/Mv)
        med.append({"sitio":s,"anio":y,"media_mg_L":float(round(m,6))})
        print(s,y,f"{m:.5f} post-mean {Mv.mean():.5f} expRelErr {exp_err:.3f}")
errs=[]
for d in med:
    i=sites.index(d['sitio']); y=d['anio']; Mv=C[:,i,(y-1)*12:y*12].mean(1); errs.append(np.mean(np.abs(d['media_mg_L']-Mv)/Mv))
print('expected mean rel err',np.mean(errs))
# alerts: prob
idx=[(sites.index(r.sitio),r.mes-1) for r in al.itertuples()]
Z=np.array([C[:,i,t]>0.03 for i,t in idx]).T  # samples x 150
p=Z.mean(0)
best=None
for th in np.arange(0.2,0.8,0.02):
    pred=p>th
    tp=(Z&pred).sum(1); fp=((~Z)&pred).sum(1); fn=(Z&~pred).sum(1)
    f1=np.mean(2*tp/np.maximum(2*tp+fp+fn,1))
    if best is None or f1>best[0]: best=(f1,th)
print('best expected F1',best, 'n uncertain', ((p>0.1)&(p<0.9)).sum())
th=best[1]
out={"alertas":[{"sitio":r.sitio,"mes":int(r.mes),"alerta":bool(p[k]>th)} for k,r in enumerate(al.itertuples())],"medias":med}
json.dump(out,open(sys.argv[1] if len(sys.argv)>1 else 'resp.json','w'))
print('n alert true',sum(a['alerta'] for a in out['alertas']))
