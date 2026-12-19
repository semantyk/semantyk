import sys; sys.path.insert(0,'/tmp/e2/r26ac07a2/s')
from load import load
import numpy as np
df=load()
o=df[df.H.notna()]
def X(d): return np.c_[np.ones(len(d)),d.frac_rural,np.log(d.ingreso_mediano)]
y=np.log(o.A/o.E)
b=np.linalg.lstsq(X(o),y,rcond=None)[0]
res=y-X(o)@b
print('b',b,'resid sd',res.std(ddof=3))
p=df[df.P.notna()]
pr=np.exp(X(p)@b)*p.E
print((p.P/pr).round(3).to_string())
print('mean log ratio',np.log(p.P/pr).mean(),'sd',np.log(p.P/pr).std())
# sd of log A from noise
print((o.sdA/o.A).round(3).describe())
