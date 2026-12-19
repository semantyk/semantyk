exec(open('/tmp/e2/r49237f0a/c.py').read().split("for m in [1,4")[0])
import json
Z=pd.read_csv(d+'zona_x.csv').id.tolist()
# residual sd at tau 0.07 -> use model avg of 5 and 6
preds=[]; 
for m in [5,6]:
    b=fit(O,m,True,0.07); preds.append(np.log(pred(b,Z,m)))
lmu=np.mean(preds,0); muA=np.exp(lmu)
# parameter uncertainty via bootstrap of observations
rng=np.random.default_rng(0); bs=[]
for i in range(300):
    idx=rng.choice(O.k.unique(),len(O.k.unique()),replace=True)
    Ob=pd.concat([O[O.k==k] for k in idx])
    bs.append(np.mean([np.log(pred(fit(Ob,m,True,0.07),Z,m)) for m in [5,6]],0))
psd=np.std(bs,0)
sdl=np.sqrt(0.075**2+psd**2)
y={};sd={}
for i,k in enumerate(Z):
    A=muA[i]; sA=A*sdl[i]
    if not np.isnan(r.p[k]):
        sp=0.02*r.p[k]; w=1/sp**2/(1/sp**2+1/sA**2)
        A2=w*r.p[k]+(1-w)*A; sA=1/np.sqrt(1/sp**2+1/sA**2); 
        print(k,'padron',r.p[k],'model',round(A),'comb',round(A2)); A=A2
    y[k]=float(r.e[k]+A); sd[k]=float(np.sqrt((0.004*r.e[k])**2+sA**2))
    print(k,round(r.e[k]),round(A),round(y[k]),round(sd[k]),round(sd[k]/y[k]*100,2))
nota=("Definición amplia = establecimientos (estricta) + productores de autoconsumo. Donde hay padrón (7 regiones) uso padrón combinado por precisión con el modelo. Donde no, modelo de A=hogares−establecimientos y padrón (12+25 obs) ajustado como A = est·exp(b0+b1·rural+b2·ln/lin ingreso), ponderado por error muestral y dispersión intrínseca ~7%; promedio de 2 variantes. sd = error de est + modelo + bootstrap de parámetros.")
json.dump({'y':y,'sd':sd,'nota':nota[:600]},open(d+'resp.json','w'),indent=1)
