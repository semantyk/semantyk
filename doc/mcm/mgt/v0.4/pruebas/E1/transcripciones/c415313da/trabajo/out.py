import numpy as np, pandas as pd, json, sys
exec(open('model.py').read().split('def kf_ll')[0])
samp=np.load(sys.argv[1] if len(sys.argv)>1 else 'samp.npy'); C=np.exp(samp)  # N,S,T
N=len(C)
# medias: minimize E|m-M|/M -> weighted median with weights 1/M
medias=[]; tab=[]
for i,s in enumerate(sites):
    for y in (0,1):
        M=C[:,i,12*y:12*y+12].mean(1); w=1/M; o=np.argsort(M); cw=np.cumsum(w[o])/w.sum()
        est=M[o][np.searchsorted(cw,0.5)]
        medias.append({"sitio":s,"anio":y+1,"media_mg_L":float(round(est,6))})
        tab.append((s,y+1,est,np.percentile(M,5),np.percentile(M,95)))
# alertas: expected F1 maximization
idx=[(si[s],m-1) for s,m in zip(Al.sitio,Al.mes)]
Z=np.array([C[:,i,t]>0.03 for i,t in idx]).T  # N x 150
pp=Z.mean(0); o=np.argsort(-pp); best=(0,0)
for k in range(1,151):
    sel=np.zeros(150,bool); sel[o[:k]]=True
    tp=(Z&sel).sum(1); f1=2*tp/(k+Z.sum(1)); e=f1.mean()
    if e>best[0]: best=(e,k)
sel=np.zeros(150,bool); sel[o[:best[1]]]=True
print('expF1',best,'npos>0.5',(pp>0.5).sum(), 'uncertain',((pp>0.1)&(pp<0.9)).sum())
al=[{"sitio":s,"mes":int(m),"alerta":bool(sel[j])} for j,(s,m) in enumerate(zip(Al.sitio,Al.mes))]
# expected rel err
err=[]
for (s,y,est,lo,hi),(i) in zip(tab,range(60)):
    pass
out=sys.argv[2] if len(sys.argv)>2 else 'resp.json'
json.dump({"alertas":al,"medias":medias},open(out,'w'))
ER=[]
k=0
for i,s in enumerate(sites):
    for y in (0,1):
        M=C[:,i,12*y:12*y+12].mean(1); ER.append(np.mean(np.abs(medias[k]['media_mg_L']-M)/M)); k+=1
print('exp mean rel err',np.mean(ER))
for (s,y,e,lo,hi),er in zip(tab,ER): print(s,y,f'{e*1000:.2f} [{lo*1000:.2f},{hi*1000:.2f}] {er:.3f}')
