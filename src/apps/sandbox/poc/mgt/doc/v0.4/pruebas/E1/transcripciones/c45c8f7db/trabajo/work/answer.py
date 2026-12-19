import sys,json;sys.path.insert(0,'/tmp/e1/c45c8f7db/work');import model2 as M,numpy as np
tag=sys.argv[1]; out=sys.argv[2]
M.NZ=401; M.Z=np.linspace(-3,3,401)
p=np.load('/tmp/e1/c45c8f7db/work/p_%s.npy'%tag)
ll,P,X=M.fb(p,post=True)
pr=(P*(X>np.log(0.03))).sum(2); E=(P*np.exp(X)).sum(2)
al=[(M.si[r.sitio],r.mes-1,r.sitio,r.mes) for r in M.AL.itertuples()]
pa=np.array([pr[i,t] for i,t,_,_ in al])
o=np.argsort(-pa); best=(0,0)
for k in range(1,len(pa)+1):
    ef=2*pa[o[:k]].sum()/(k+pa.sum())
    if ef>best[0]: best=(ef,k)
sel=set(o[:best[1]].tolist())
print('expF1',best, 'thr p',pa[o[best[1]-1]], 'npos exp',pa.sum())
res={'alertas':[{'sitio':s,'mes':int(m),'alerta':bool(j in sel)} for j,(i,t,s,m) in enumerate(al)],
     'medias':[{'sitio':s,'anio':y+1,'media_mg_L':float(E[i,12*y:12*y+12].mean())} for i,s in enumerate(M.sites) for y in (0,1)]}
json.dump(res,open(out,'w'),indent=0)
np.save(out+'.pa.npy',pa); np.save(out+'.E.npy',E)
