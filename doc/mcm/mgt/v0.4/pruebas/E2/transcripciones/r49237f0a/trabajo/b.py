exec(open('/tmp/e2/r49237f0a/a.py').read().split("pd.set_option")[0])
import numpy as np
from scipy.optimize import least_squares
# observations of autoconsumo rate: from A (sd .015*h) and p (sd .02*p)
obs=[]
for k in r.index:
    if not np.isnan(r.A[k]): obs.append((k,r.A[k],0.015*r.h[k]*1.0 + 0, 'h'))
    if not np.isnan(r.p[k]): obs.append((k,r.p[k],0.02*r.p[k],'p'))
O=pd.DataFrame(obs,columns=['k','v','s','src'])
O['s']=np.sqrt(O.s**2+ (0.004*r.e[O.k].values)**2*(O.src=='h'))
X=r.loc[O.k]
def feats(X,m):
    R=X.frac_rural.values; L=np.log(X.ingreso_mediano.values)
    if m==0: return np.c_[np.ones(len(R)),R]
    if m==1: return np.c_[np.ones(len(R)),R,L]
    if m==2: return np.c_[np.ones(len(R)),R,L,R*L]
    if m==3: return np.c_[np.ones(len(R)),R,R**2,L]
    if m==4: return np.c_[np.ones(len(R)),R,X.ingreso_mediano.values]
def fit(Oi,m,log=True,tau=0.1):
    Xi=r.loc[Oi.k]; F=feats(Xi,m); P=Xi.poblacion.values
    def res(b):
        mu=P*(np.exp(F@b) if log else F@b)
        sd=np.sqrt(Oi.s.values**2+(tau*mu)**2)
        return (Oi.v.values-mu)/sd
    b0=np.zeros(F.shape[1]); b0[0]=-3 if log else 0.05
    return least_squares(res,b0).x
def pred(b,ks,m,log=True):
    Xi=r.loc[ks]; F=feats(Xi,m); P=Xi.poblacion.values
    return P*(np.exp(F@b) if log else F@b)
for log in [True,False]:
  for m in range(5):
    errs=[]
    for k in O.k.unique():
        tr=O[O.k!=k]; b=fit(tr,m,log)
        te=O[O.k==k]; mu=pred(b,[k],m,log)[0]
        y=te.v.mean()
        # relative error on total amplio
        errs.append(abs(mu-y)/(r.e[k]+y))
    b=fit(O,m,log)
    print(log,m,np.round(np.mean(errs)*100,3),np.round(np.max(errs)*100,2),np.round(b,3))
for m in [1,4]:
    b=fit(O,m,True)
    mu=pred(b,O.k.values,1 if m==1 else 4,True)
    O['mu%d'%m]=mu
O['rz']=(O.v-O.mu1)/O.mu1
O['rz4']=(O.v-O.mu4)/O.mu4
O['rural']=r.frac_rural[O.k].values; O['inc']=r.ingreso_mediano[O.k].values
print(O.sort_values('rz').to_string())
