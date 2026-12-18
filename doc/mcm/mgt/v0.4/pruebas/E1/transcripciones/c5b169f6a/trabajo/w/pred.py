import sys; MODEL=sys.argv[1]; OUT=sys.argv[2]; sys.argv=['x',MODEL]
exec(open('w/hmm.py').read())
th=np.load(f'w/th_{MODEL}.npy'); d=unpack(th)
ll,post,al,K,X,E=fb(d,back=True)
lT=np.log(0.03)
pexc=(post*(X>lT)).sum(2)  # S,T
al_=pd.read_csv('alertas.csv')
p=np.array([pexc[si[r.sitio],r.mes-1] for r in al_.itertuples()])
o=np.argsort(-p); cs=np.cumsum(p[o]); ks=np.arange(1,len(p)+1); ef=2*cs/(ks+p.sum()); k=ks[np.argmax(ef)]
sel=np.zeros(len(p),bool); sel[o[:k]]=True
print('alerts k',k,'expF1',ef.max(),'p cut',p[o[k-1]], 'n p>.5',(p>.5).sum())
rng=np.random.default_rng(0); NS=4000
M=np.zeros((S,2,NS))
for i in range(S):
    U=np.zeros((NS,T),int)
    U[:,T-1]=rng.choice(NG,NS,p=al[i,T-1])
    for t in range(T-2,-1,-1):
        w=al[i,t][None,:]*K[:,U[:,t+1]].T  # NS,G
        w/=w.sum(1,keepdims=True); c=w.cumsum(1); U[:,t]=(rng.random((NS,1))<c).argmax(1)
    xs=X[i][np.arange(T)[None,:],U]
    v=np.exp(xs); M[i,0]=v[:,:12].mean(1); M[i,1]=v[:,12:].mean(1)
est=np.zeros((S,2))
for i in range(S):
    for y in range(2):
        s=np.sort(M[i,y]); w=1/s; c=np.cumsum(w)/w.sum(); est[i,y]=s[np.searchsorted(c,0.5)]
cv=M.std(2)/M.mean(2)
print('mean cv',cv.mean())
res={'alertas':[{'sitio':r.sitio,'mes':int(r.mes),'alerta':bool(sel[j])} for j,r in enumerate(al_.itertuples())],
     'medias':[{'sitio':s,'anio':y+1,'media_mg_L':float(est[si[s],y])} for s in sites for y in range(2)]}
json.dump(res,open(OUT,'w'))
np.save(OUT+'.p.npy',p); np.save(OUT+'.est.npy',est)
for s in sites: i=si[s]; print(s, np.round(est[i]*1000,2), np.round(cv[i],2))
