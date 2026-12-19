import pandas as pd, numpy as np
exec(open('b.py').read().split("pd.set_option")[0])
d['s']=d.sdA/d.A
specs={'pop_RI':('poblacion',['R','I']),'e_RI':('e',['R','I']),'pop_RIer':('poblacion',['R','I','er']),'pop_RIq':('poblacion',['R','I','RR']),'pop_RIx':('poblacion',['R','I','RI']),'pop_RIlp':('poblacion',['R','I','lp']),'e_RIer':('e',['R','I','er'])}
def X(df,c):
    m={'R':df.frac_rural.values,'I':df.ingreso_mediano.values,'er':df.e.values/df.poblacion.values,'RR':df.frac_rural.values**2,'RI':df.frac_rural.values*df.ingreso_mediano.values,'lp':np.log(df.poblacion.values)}
    return np.column_stack([np.ones(len(df))]+[m[k] for k in c])
def fit(df,base,c,tau):
    W=1/np.sqrt(df.s.values**2+tau**2); y=np.log(df.A.values/df[base].values)
    b,*_=np.linalg.lstsq(X(df,c)*W[:,None],y*W,rcond=None); return b
for n,(base,c) in specs.items():
  for tau in [0.05,0.1]:
    raw=[];rawp=[]
    for g in d.index.unique():
        tr=d.drop(g);te=d.loc[[g]]
        b=fit(tr,base,c,tau); lo=np.log(te.A.values/te[base].values)-X(te,c)@b
        raw.append(lo[-1])
        if (te.src=='p').any(): rawp.append(lo[list(te.src).index('p')])
    b=fit(d,base,c,tau)
    # residual sd estimate for padron
    print(n,tau,np.mean(np.abs(raw)).round(4),np.mean(np.abs(rawp)).round(4),np.round(b,4))
