import sys; sys.path.insert(0,'/tmp/e2/r26ac07a2/s')
from load import load
import numpy as np, pandas as pd
df=load()
o=df[df.H.notna()].copy()
def X(d,kind):
    r=d.frac_rural.values; li=np.log(d.ingreso_mediano.values); 
    one=np.ones(len(d))
    if kind=='lin': return np.c_[one,r,li]
    if kind=='quad': return np.c_[one,r,r**2,li]
    if kind=='int': return np.c_[one,r,li,r*li]
    if kind=='quadint': return np.c_[one,r,r**2,li,r*li]
    if kind=='logr': return np.c_[one,np.log(r),li]
    if kind=='logr2': return np.c_[one,r,np.log(r),li]
def run(base,kind,uselog,data):
    d=data.copy()
    y=d.A/d[base] if base!='none' else d.A
    res=[]
    for i in range(len(d)):
        m=np.ones(len(d),bool); m[i]=False
        Xt=X(d[m],kind); yt=y.values[m]
        if uselog: yt=np.log(yt)
        b=np.linalg.lstsq(Xt,yt,rcond=None)[0]
        pr=X(d.iloc[[i]],kind)@b
        if uselog: pr=np.exp(pr)
        Ahat=pr[0]*d[base].values[i]
        Hhat=d.E.values[i]+Ahat
        res.append(abs(Hhat-d.H.values[i])/d.H.values[i])
    return np.mean(res)
for base in ['poblacion','E']:
  for kind in ['lin','quad','int','quadint','logr','logr2']:
    for ul in [False,True]:
      print(base,kind,ul,round(run(base,kind,ul,o),4))
