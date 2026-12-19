import numpy as np, pandas as pd, json, sys
D='/tmp/e1/c7e85a0a3/'
tags=sys.argv[1].split(','); out=sys.argv[2]; pthr=float(sys.argv[3]) if len(sys.argv)>3 else 0.5
samp={}
for tg in tags:
    z=np.load(D+f'w/samp_{tg}.npz')
    for s in z.files: samp[s]=np.vstack([samp[s],z[s]]) if s in samp else z[s]
Al=pd.read_csv(D+'alertas.csv')
al=[]; probs=[]
for _,r in Al.iterrows():
    p=(np.exp(samp[r.sitio][:,r.mes-1])>0.03).mean(); probs.append(p)
    al.append(dict(sitio=r.sitio,mes=int(r.mes),alerta=bool(p>pthr)))
probs=np.array(probs)
# expected F1 under independence for given threshold
for th in [0.3,0.4,0.5,0.6]:
    pred=probs>th; tp=probs[pred].sum(); fp=(1-probs[pred]).sum(); fn=probs[~pred].sum()
    print(th,pred.sum(),round(2*tp/(2*tp+fp+fn),3))
med=[]
for s in sorted(samp):
    for y in [1,2]:
        M=np.exp(samp[s][:,12*(y-1):12*y]).mean(1)
        # minimize E|m-M|/M : weighted median with weights 1/M
        o=np.argsort(M); w=1/M[o]; cw=np.cumsum(w)/w.sum()
        m=M[o][np.searchsorted(cw,0.5)]
        med.append(dict(sitio=s,anio=y,media_mg_L=float(round(m,6))))
        print(s,y,round(m,5),round(np.median(M),5),round(np.std(M)/np.mean(M),3))
json.dump(dict(alertas=al,medias=med),open(out,'w'))
print('n alert true',sum(a['alerta'] for a in al), 'uncertain',((probs>0.2)&(probs<0.8)).sum())
