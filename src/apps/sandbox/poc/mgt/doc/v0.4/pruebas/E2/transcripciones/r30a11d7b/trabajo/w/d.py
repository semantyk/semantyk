import pandas as pd, numpy as np, json
exec(open('/tmp/e2/r30a11d7b/w/c.py').read().split("pidx=")[0])
z=pd.read_csv(d+'zona_x.csv').id.tolist()
ms=[['1','fr','linc'],['1','fr','inc'],['1','fr','linc','linc2']]
Y={};S={}
preds=[];aic=[]
for m in ms:
    yv=np.log(t.ae); w=1/((t.sr/t.ar)**2); Xt=X(t,m); W=np.sqrt(w.values)
    b,res,_,_=np.linalg.lstsq(Xt*W[:,None],yv.values*W,rcond=None)
    r=(yv.values-Xt@b)*W; chi=max(1,(r**2).sum()/(len(t)-len(m)))
    cov=np.linalg.inv((Xt*W[:,None]).T@(Xt*W[:,None]))*chi
    te=df.loc[z]; Xz=X(te,m)
    lp=Xz@b; lv=np.einsum('ij,jk,ik->i',Xz,cov,Xz)
    preds.append((lp,lv)); aic.append((r**2).sum()+2*len(m)); print(m,b,chi)
aw=np.exp(-(np.array(aic)-min(aic))/2); aw/=aw.sum(); print('aw',aw)
P=np.array([p[0] for p in preds]); Q=np.array([p[1] for p in preds])
lp=(aw[:,None]*P).sum(0); lv=(aw[:,None]*(Q+(P-lp)**2)).sum(0)
te=df.loc[z]
lv=lv+0.01**2  # small intrinsic
Am=np.exp(lp)*te.e.values; Av=(Am**2)*lv
for k,i in enumerate(z):
    a,v=Am[k],Av[k]
    if not np.isnan(te.p[i]):
        vp=(0.02*te.p[i])**2; a2=(a/v+te.p[i]/vp)/(1/v+1/vp); v2=1/(1/v+1/vp)
        print(i,'model',round(a),'pad',te.p[i],'comb',round(a2), round((a-te.p[i])/np.sqrt(v+vp),2)); a,v=a2,v2
    Y[i]=float(te.e[i]+a); S[i]=float(np.sqrt(v+(0.004*te.e[i])**2))
for i in z: print(i, round(Y[i]), round(S[i]), round(S[i]/Y[i]*100,2))
json.dump({"y":Y,"sd":S,"nota":"Amplia = estricta (establecimientos) + autoconsumo. Autoconsumo observado = hogares-estab (25 reg.) y padron (12), combinados por varianza inversa (concuerdan dentro del ruido). Modelo log(autoconsumo/estab) ~ frac_rural + ln(ingreso) (promedio AIC de 3 variantes), ponderado por error; chi2 reducido ~1.2, LOO en padron ~0.3% de Y. En zona X con padron se combina padron y modelo. sd: parametros + 1% intrinseco + 0.4% de estab."},open(d+'resp.json','w'),indent=1)
