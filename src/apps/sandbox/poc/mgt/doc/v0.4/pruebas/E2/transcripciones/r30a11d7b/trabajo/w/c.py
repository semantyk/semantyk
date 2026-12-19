import pandas as pd, numpy as np
exec(open('/tmp/e2/r30a11d7b/w/b.py').read().split("import itertools")[0].replace("print(t[","#"))
def X(dd,kind):
    fr=dd.frac_rural.values; inc=dd.ingreso_mediano.values
    cols={'1':np.ones(len(dd)),'fr':fr,'fr2':fr**2,'linc':np.log(inc),'inc':inc,'frlinc':fr*np.log(inc),'lfr':np.log(fr),'linc2':np.log(inc)**2,'lfr2':np.log(fr)**2,'frinc':fr*inc}
    return np.column_stack([cols[k] for k in kind])
models=[['1','fr','linc'],['1','fr','inc'],['1','fr','fr2','linc'],['1','lfr','linc'],['1','fr','lfr','linc'],['1','fr','linc','linc2'],['1','fr','lfr','linc','frlinc'],['1','fr','fr2','frlinc'],['1','fr','fr2','linc','frlinc']]
def fit(tr,m,target):
    if target=='ar': yv=tr.ar; w=1/(tr.sr**2)
    elif target=='ae': yv=tr.ae; w=1/((tr.sr*tr.poblacion/tr.e)**2)
    elif target=='lae': yv=np.log(tr.ae); w=1/((tr.sr/tr.ar)**2+0.0**2)
    else: yv=np.log(tr.ar); w=1/((tr.sr/tr.ar)**2)
    Xt=X(tr,m); W=np.sqrt(w.values)
    b=np.linalg.lstsq(Xt*W[:,None],yv.values*W,rcond=None)[0]
    res=(yv.values-Xt@b)*W
    return b, (res**2).sum()/(len(tr)-len(m))
def pred(te,m,b,target):
    pr=X(te,m)@b
    if target=='ar': return pr*te.poblacion.values
    if target=='ae': return pr*te.e.values
    if target=='lae': return np.exp(pr)*te.e.values
    return np.exp(pr)*te.poblacion.values
pidx=[i for i in t.index if not np.isnan(t.p[i])]
for target in ['log','lae','ar','ae']:
  for m in models:
    errs=[];errall=[]
    for i in t.index:
        tr=t.drop(i); te=t.loc[[i]]
        b,_=fit(tr,m,target); Ap=pred(te,m,b,target)[0]
        Y=te.e.values[0]+te.A.values[0]
        z=abs(Ap-te.A.values[0])/Y
        errall.append(z)
        if i in pidx: errs.append(z)
    b,chi=fit(t,m,target)
    print(target,m,'pad',round(np.mean(errs)*100,3),'all',round(np.mean(errall)*100,3),'redchi2',round(chi,2))
