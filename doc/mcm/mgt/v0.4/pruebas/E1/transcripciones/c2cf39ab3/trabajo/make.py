import numpy as np, pandas as pd, json, sys
files=sys.argv[2:]; out=sys.argv[1]
C=np.concatenate([np.load(f) for f in files])
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv'); AL=pd.read_csv('alertas.csv')
sites=sorted(set(A.sitio)|set(B.sitio)); si={s:i for i,s in enumerate(sites)}
al=[]; ps=[]
for r in AL.itertuples():
    p=(C[:,si[r.sitio],r.mes-1]>0.03).mean(); ps.append(p)
    al.append(dict(sitio=r.sitio,mes=int(r.mes),alerta=bool(p>0.45)))
ps=np.array(ps); print('pos',(ps>0.45).sum(),'uncertain',((ps>0.1)&(ps<0.9)).sum())
med=[]
for s in sites:
    for y in (1,2):
        M=C[:,si[s],(y-1)*12:y*12].mean(1)
        cand=np.quantile(M,np.linspace(0.02,0.98,97)); w=1/M
        loss=[(np.abs(c-M)*w).mean() for c in cand]; best=cand[int(np.argmin(loss))]
        med.append(dict(sitio=s,anio=y,media_mg_L=round(float(best),6)))
        print(s,y,round(M.mean()*1000,2),round(best*1000,2),'cv',round(M.std()/M.mean(),3),'exp loss',round(min(loss),3))
json.dump(dict(alertas=al,medias=med),open(out,'w'))
