import sys, json; sys.path.insert(0,'/tmp/e2/r26ac07a2/s')
from load import load
import numpy as np
from scipy.optimize import minimize
df=load()
def X(d,kind):
    r=d.frac_rural.values; li=np.log(d.ingreso_mediano.values)
    cols=[np.ones(len(d)),r,li]
    if 'q' in kind: cols.append(r**2)
    if 'i' in kind: cols.append(r*li)
    return np.c_[tuple(cols)]
o=df[df.H.notna()]; p=df[df.P.notna()]
# observations of log(A/E)
yo=np.log(o.A/o.E).values; so=(o.sdA/o.A).values
yp=np.log(p.P/p.E).values; sp=np.full(len(p),np.hypot(0.02,0.004))
def fit(kind):
    Xa=np.r_[X(o,kind),X(p,kind)]; ya=np.r_[yo,yp]; sa=np.r_[so,sp]
    def nll(lt):
        t=np.exp(lt); v=sa**2+t**2; W=1/v
        b=np.linalg.solve(Xa.T@(Xa*W[:,None]),Xa.T@(W*ya))
        r=ya-Xa@b
        return 0.5*np.sum(r**2/v+np.log(v)),b
    lt=minimize(lambda z:nll(z[0])[0],[np.log(0.03)],method='Nelder-Mead').x[0]
    val,b=nll(lt)
    return b,np.exp(lt),val,Xa,ya,sa
for k in ['','q','i','qi']:
    b,t,v,*_=fit(k); print(k,b.round(3),'tau',round(t,4),'nll',round(v,2),'aic',round(2*v+2*(len(b)+1),2))

b,t,v,Xa,ya,sa=fit('')
W=1/(sa**2+t**2); cov=np.linalg.inv(Xa.T@(Xa*W[:,None]))
zx=[l.strip() for l in open('/tmp/e2/r26ac07a2/zona_x.csv').read().split()[1:]]
Y={};S={}
for rg in zx:
    row=df.loc[[rg]]; x=X(row,'')[0]
    m=x@b; vm=x@cov@x+t**2
    if not np.isnan(row.P.values[0]):
        yp_=np.log(row.P.values[0]/row.E.values[0]); vp=0.02**2+0.004**2
        m=(m/vm+yp_/vp)/(1/vm+1/vp); vm=1/(1/vm+1/vp)
    E=row.E.values[0]; A=E*np.exp(m+vm/2*0)
    sdA=A*np.sqrt(vm)
    Y[rg]=float(E+A); S[rg]=float(np.hypot(0.004*E,sdA))
    print(rg,round(E),round(A),round(Y[rg]),round(S[rg]),round(S[rg]/Y[rg],4))
# in-sample check on H
pr=o.E*(1+np.exp(X(o,'')@b)); print('in-sample mean rel err vs H',np.mean(abs(pr-o.H)/o.H))
nota=("Forma comun: amplia = estricta + autoconsumo (A). A=H-E en 25 regiones y padron P en 12 miden lo mismo (P/pred~1.00, sin sesgo). "
"Modelo log(A/E)=b0+b1*rural+b2*log(ingreso) ajustado por ML con errores conocidos de H, E y P y dispersion intrinseca (~0.9%). "
"Prediccion y=E+A; donde hay padron se combina P con el modelo por inversa de varianza. sd: error de E (0.4%) + incertidumbre de A.")
json.dump({'y':Y,'sd':S,'nota':nota[:600]},open('/tmp/e2/r26ac07a2/resp1.json','w'),indent=1)
print(len(nota))
