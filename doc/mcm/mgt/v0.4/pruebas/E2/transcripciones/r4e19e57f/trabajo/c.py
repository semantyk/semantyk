exec(open('/tmp/e2/r4e19e57f/a.py').read().split("pd.set_option")[0])
import numpy as np
r['sdD']=np.sqrt((.015*r.H)**2+(.004*r.E)**2)
def cols(df,form):
    f=df.frac_rural.values; i=df.ingreso_mediano.values
    c={'1':np.ones(len(df)),'f':f,'i':i,'f2':f**2,'i2':i**2,'fi':f*i,'li':np.log(i)}
    return np.column_stack([c[k] for k in form])
# observations: D regions (y=log(D/E), sd = sdD/D), P regions (y=log(P/E)+?, sd=.02 plus E err)
obsD=r[r.H.notna()]; obsP=r[r.P.notna()]
def fit(form,useP,Pscale=True,wt=True,extra=0.0):
    A=[cols(obsD,form)]; y=[np.log(obsD.D/obsD.E).values]; s=[np.sqrt((obsD.sdD/obsD.D)**2+extra**2).values]
    if useP:
        Ap=cols(obsP,form)
        if Pscale: 
            A=[np.column_stack([A[0],np.zeros(len(obsD))])]; Ap=np.column_stack([Ap,np.ones(len(obsP))])
        A.append(Ap); y.append(np.log(obsP.P/obsP.E).values); s.append(np.sqrt(.02**2+.004**2+extra**2)*np.ones(len(obsP)))
    A=np.vstack(A); y=np.concatenate(y); s=np.concatenate(s)
    W=1/s if wt else np.ones_like(s)
    b,*_=np.linalg.lstsq(A*W[:,None],y*W,rcond=None)
    res=(y-A@b)/s
    return b,res,A,y,s
for form in [['1','f','i'],['1','f','li'],['1','f','i','f2'],['1','f','i','i2'],['1','f','i','fi']]:
  for useP in [False,True]:
    b,res,A,y,s=fit(form,useP)
    n=len(y);p=A.shape[1]
    print(form,useP,np.round(b,4),'chi2/dof',round((res**2).sum()/(n-p),2))
