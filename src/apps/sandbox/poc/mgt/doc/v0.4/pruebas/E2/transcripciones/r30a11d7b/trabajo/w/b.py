import pandas as pd, numpy as np
exec(open('/tmp/e2/r30a11d7b/w/a.py').read().split("pd.set_option")[0])
# combined autoconsumo estimate & variance
A=[];V=[]
for i in df.index:
    ests=[];vs=[]
    if not np.isnan(df.h[i]):
        ests.append(df.h[i]-df.e[i]); vs.append((0.015*df.h[i])**2+(0.004*df.e[i])**2)
    if not np.isnan(df.p[i]):
        ests.append(df.p[i]); vs.append((0.02*df.p[i])**2)
    if ests:
        w=1/np.array(vs); A.append((w*ests).sum()/w.sum()); V.append(1/w.sum())
    else: A.append(np.nan);V.append(np.nan)
df['A']=A;df['V']=V
t=df.dropna(subset=['A']).copy()
t['ar']=t.A/t.poblacion; t['sr']=np.sqrt(t.V)/t.poblacion
t['ae']=t.A/t.e
print(t[['frac_rural','ingreso_mediano','ar','sr','ae','er']].sort_values('frac_rural').to_string())
import itertools
def X(dd,kind):
    fr=dd.frac_rural.values; inc=dd.ingreso_mediano.values
    cols={'1':np.ones(len(dd)),'fr':fr,'fr2':fr**2,'linc':np.log(inc),'inc':inc,'frlinc':fr*np.log(inc),'er':dd.er.values}
    return np.column_stack([cols[k] for k in kind])
models=[['1','fr'],['1','fr','fr2'],['1','fr','linc'],['1','fr','fr2','linc'],['1','fr','inc'],['1','fr','frlinc'],['1','fr','fr2','frlinc'],['fr'],['fr','fr2'],['fr','frlinc'],['fr','fr2','linc'],['1','fr','fr2','linc','frlinc']]
for target in ['ar','ae','log']:
  for m in models:
    errs=[]
    for i in range(len(t)):
        tr=t.drop(t.index[i]); te=t.iloc[[i]]
        if target=='ar': yv=tr.ar; w=1/(tr.sr**2+ (0.005)**2)
        elif target=='ae': yv=tr.ae; w=1/((tr.sr*tr.poblacion/tr.e)**2+0.005**2)
        else: yv=np.log(tr.ar); w=1/((tr.sr/tr.ar)**2+0.05**2)
        Xt=X(tr,m); W=np.sqrt(w.values)
        b=np.linalg.lstsq(Xt*W[:,None],yv.values*W,rcond=None)[0]
        pr=X(te,m)@b
        if target=='ar': Ap=pr[0]*te.poblacion.values[0]
        elif target=='ae': Ap=pr[0]*te.e.values[0]
        else: Ap=np.exp(pr[0])*te.poblacion.values[0]
        Y=te.e.values[0]+te.A.values[0]
        errs.append(abs(Ap-te.A.values[0])/Y)
    print(target,m,round(np.mean(errs)*100,3),round(np.max(errs)*100,2))
