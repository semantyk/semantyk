import pandas as pd, numpy as np
exec(open('b.py').read().split("pd.set_option")[0])
d['ly']=np.log(d.y_pop); d['s']=d.sdA/d.A
d['li']=np.log(d.ingreso_mediano)
def X(df,spec):
    cols=[np.ones(len(df))]
    R=df.frac_rural.values; I=df.li.values
    if 'r' in spec: cols.append(R)
    if 'q' in spec: cols.append(R**2)
    if 'L' in spec: cols.append(np.log(R))
    if 'i' in spec: cols.append(I)
    if 'x' in spec: cols.append(R*I)
    if 'I' in spec: cols.append(df.ingreso_mediano.values)
    return np.column_stack(cols)
def fit(df,spec,tau):
    Xm=X(df,spec); w=1/(df.s.values**2+tau**2)
    W=np.sqrt(w)
    b,*_=np.linalg.lstsq(Xm*W[:,None],df.ly.values*W,rcond=None)
    return b
for spec in ['r','rq','L','rL','ri','rqi','Li','rLi','rLix','rqI','rI','LI','rLI']:
  best=None
  for tau in [0.03,0.05,0.08,0.1,0.15,0.2]:
    # LOO by region
    errs=[]
    for g in d.index.unique():
        tr=d.drop(g); te=d.loc[[g]]
        b=fit(tr,spec,tau)
        pr=X(te,spec)@b
        errs.extend(list((te.ly.values-pr)/np.sqrt(te.s.values**2+tau**2)))
        # store raw
    raw=[]
    for g in d.index.unique():
        tr=d.drop(g); te=d.loc[[g]]
        b=fit(tr,spec,tau); pr=X(te,spec)@b
        raw.extend(list(te.ly.values-pr)[:1] if True else [])
    raw=np.array(raw)
    # use padron-preferred obs
    msg=(tau,np.sqrt(np.mean(np.array(errs)**2)),np.sqrt(np.mean(raw**2)),np.mean(np.abs(raw)))
    if best is None or msg[3]<best[3]: best=msg
  print(spec,np.round(best,4))
