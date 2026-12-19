import numpy as np, pandas as pd
from scipy.optimize import least_squares
d=pd.concat([pd.read_csv('../regimen_bajo.csv'),pd.read_csv('../regimen_alto.csv')])
x,y,z=d.x.values,d.y.values,d.z.values
zx=pd.read_csv('../zona_x.csv').x.values
def H(p,xx):
    Ki,w,ze,a,b=p; s=1j*xx
    return Ki*(s*s+2*ze*w*s+w*w)/((s+a)*(s+b))
def chi(p):
    f=H(p,x); return np.r_[(np.abs(f)-y)/(0.01*y),(np.angle(f)-z)/(0.01*np.abs(z))]
p0=np.load('p.npy')
def fitfix(fix):
    free=[i for i in range(5) if i not in fix]
    def r(q):
        p=p0.copy(); p[free]=q
        for k,v in fix.items(): p[k]=v
        return chi(p)
    if not free:
        p=p0.copy()
        for k,v in fix.items(): p[k]=v
        return (chi(p)**2).sum(),p
    s=least_squares(r,p0[free],method='lm'); p=p0.copy(); p[free]=s.x
    for k,v in fix.items(): p[k]=v
    return 2*s.cost,p
yb=np.abs(H(p0,zx))
for fix in [{},{0:1.2},{2:0.25},{1:28},{0:1.2,1:28,2:0.25},{0:1.2,1:28,2:0.25,3:7},{0:1.2,1:28,2:0.25,3:7,4:224},{3:7},{2:0.2},{2:0.3},{0:1.2,2:0.25}]:
    c,p=fitfix(fix); yp=np.abs(H(p,zx))
    print(fix, round(c,2), np.round(p,4), 'diff vs best mean rel', np.round(np.mean(np.abs(yp-yb)/yb),4))
