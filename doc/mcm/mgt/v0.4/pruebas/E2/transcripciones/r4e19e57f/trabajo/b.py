exec(open('/tmp/e2/r4e19e57f/a.py').read().split("pd.set_option")[0])
import numpy as np
h=r[r.H.notna()].copy()
def X(df,form):
    f=df.frac_rural; i=df.ingreso_mediano
    cols={'1':np.ones(len(df)),'lf':np.log(f),'li':np.log(i),'f':f,'i':i,'lf_li':np.log(f)*np.log(i)}
    return np.column_stack([cols[c] for c in form])
# weights: sd of D = sqrt((.015H)^2+(.004E)^2); on log scale sd/D
h['sdD']=np.sqrt((.015*h.H)**2+(.004*h.E)**2)
for target in ['d_pop','d_E']:
  for form in [['1','lf','li'],['1','lf'],['1','f','i'],['1','lf','li','lf_li'],['1','lf','i']]:
    y=np.log(h[target]); w=(h.D/h.sdD)**2
    w=np.minimum(w,np.inf)
    A=X(h,form)
    # LOO with weights incl model var: first unweighted OLS
    n=len(h); errs=[]
    for k in range(n):
        m=np.ones(n,bool); m[k]=False
        b=np.linalg.lstsq(A[m],y[m],rcond=None)[0]
        pred=np.exp(A[k]@b)*(h.poblacion.iloc[k] if target=='d_pop' else h.E.iloc[k])
        errs.append((pred+h.E.iloc[k]-h.H.iloc[k])/h.H.iloc[k])
    b=np.linalg.lstsq(A,y,rcond=None)[0]; res=y-A@b
    print(target,form,np.round(b,3),'rmse_log',round(np.sqrt(np.mean(res**2)),3),'LOO mean|relH|',round(np.mean(np.abs(errs)),4))
