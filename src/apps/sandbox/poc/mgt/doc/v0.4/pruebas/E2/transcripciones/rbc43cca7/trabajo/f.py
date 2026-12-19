import pandas as pd, numpy as np
exec(open('b.py').read().split("pd.set_option")[0])
d['s']=d.sdA/d.A
def X(df,c):
    R=df.frac_rural.values;I=df.ingreso_mediano.values
    m={'R':R,'I':I,'RR':R**2,'II':I**2,'lI':np.log(I),'RI':R*I,'lR':np.log(R)}
    return np.column_stack([np.ones(len(df))]+[m[k] for k in c])
def fit(df,c,tau,ycol='le'):
    W=1/np.sqrt(df.s.values**2+tau**2); y=np.log(df.A.values/df.e.values)
    b,*_=np.linalg.lstsq(X(df,c)*W[:,None],y*W,rcond=None); return b
for c in [['R','I'],['R','I','RR'],['R','I','II'],['R','lI'],['R','I','RI'],['R','I','lR']]:
  for tau in [0.0,0.01,0.02,0.04]:
    rawp=[];rawh=[];zp=[]
    for g in d.index.unique():
        tr=d.drop(g);te=d.loc[[g]]
        b=fit(tr,c,tau); lo=np.log(te.A.values/te.e.values)-X(te,c)@b
        for k,src in enumerate(te.src):
            (rawp if src=='p' else rawh).append(lo[k])
    print(c,tau,'p',np.mean(np.abs(rawp)).round(4),'p rmse',np.sqrt(np.mean(np.square(rawp))).round(4),'h',np.mean(np.abs(rawh)).round(4),np.round(fit(d,c,tau),4))
