import pickle, numpy as np, pandas as pd, json, sys
files=sys.argv[1].split(','); out=sys.argv[2]; pthr=float(sys.argv[3]) if len(sys.argv)>3 else None
th=[];lf=[]
for f in files:
    d=pickle.load(open(f,'rb')); sites=d['sites']
    th+= [s['theta'] for s in d['samples']]; lf+=[s['logf'] for s in d['samples']]
th=np.array(th); C=np.exp(th)  # N,S,M
print('N',len(th),'logf',np.mean(lf,0),np.std(lf,0))
si={s:i for i,s in enumerate(sites)}
al=pd.read_csv('alertas.csv')
p=np.array([(C[:,si[s],m-1]>0.03).mean() for s,m in zip(al.sitio,al.mes)])
# expected F1 maximization
order=np.argsort(-p); best=(0,0)
for k in range(0,len(p)+1):
    tp=p[order[:k]].sum(); ef1=2*tp/(k+p.sum()) if k+p.sum()>0 else 0
    if ef1>best[0]: best=(ef1,k)
k=best[1]; flag=np.zeros(len(p),bool); flag[order[:k]]=True
if pthr is not None: flag=p>pthr
print('expF1',best, 'npos',flag.sum(), 'sum p',p.sum(), 'uncertain', ((p>0.1)&(p<0.9)).sum())
alerts=[dict(sitio=s,mes=int(m),alerta=bool(f)) for s,m,f in zip(al.sitio,al.mes,flag)]
med=[]
for s in sites:
    for y in (1,2):
        mm=C[:,si[s],(y-1)*12:y*12].mean(1)
        # minimize E|m-M|/M -> weighted median with weights 1/M
        o=np.argsort(mm); w=1/mm[o]; cw=np.cumsum(w)/w.sum()
        est=mm[o][np.searchsorted(cw,0.5)]
        med.append(dict(sitio=s,anio=y,media_mg_L=round(float(est),6)))
        # expected rel err
json.dump(dict(alertas=alerts,medias=med),open(out,'w'))
M=pd.DataFrame(med); print(M.pivot(index='sitio',columns='anio',values='media_mg_L').round(4).T.to_string())
# expected rel error
ere=[]
for r in med:
    mm=C[:,si[r['sitio']],(r['anio']-1)*12:r['anio']*12].mean(1); ere.append(np.mean(abs(r['media_mg_L']-mm)/mm))
print('exp rel err',np.mean(ere), 'max',np.max(ere))
np.save(out+'.p.npy',p)
