import pandas as pd, numpy as np
from scipy.optimize import least_squares
exec(open('b.py').read().split("pd.set_option")[0])
d['s']=d.sdA/d.A
models={
 'add_exp': (lambda t,R,I: t[0]+t[1]*R**t[2]*np.exp(-t[3]*I), [0.02,0.3,1.5,0.05]),
 'add_pow': (lambda t,R,I: t[0]+t[1]*R**t[2]*I**(-t[3]), [0.02,0.5,1.5,0.5]),
 'mult_exp': (lambda t,R,I: np.exp(t[0]+t[1]*R+t[2]*I), [-4,2.5,-0.05]),
 'add_lin_exp': (lambda t,R,I: (t[0]+t[1]*R+t[4]*R**2)*np.exp(-t[3]*I), [0.02,0.1,1.5,0.05,0.1]),
 'add_pow2': (lambda t,R,I: t[0]*I**(-t[4])+t[1]*R**t[2]*I**(-t[3]), [0.02,0.5,1.5,0.5,0.1]),
}
def fit(df,f,t0,tau):
    R=df.frac_rural.values;I=df.ingreso_mediano.values;y=df.A.values/df.poblacion.values;s=np.sqrt(df.s.values**2+tau**2)
    res=least_squares(lambda t:(np.log(np.maximum(f(t,R,I),1e-9))-np.log(y))/s,t0,max_nfev=5000)
    return res.x
for name,(f,t0) in models.items():
  for tau in [0.02,0.05,0.1]:
    raw=[];rawp=[]
    for g in d.index.unique():
        tr=d.drop(g); te=d.loc[[g]]
        t=fit(tr,f,t0,tau)
        pr=np.log(f(t,te.frac_rural.values,te.ingreso_mediano.values))
        lo=np.log(te.A.values/te.poblacion.values)-pr
        raw.append(lo[-1]) # prefer padron (second) when both
        if (te.src=='p').any(): rawp.append(lo[list(te.src).index('p')])
    raw=np.array(raw);rawp=np.array(rawp)
    tfull=fit(d,f,t0,tau)
    print(name,tau,'loo mae',np.mean(np.abs(raw)).round(4),'rmse',np.sqrt(np.mean(raw**2)).round(4),'padron mae',np.mean(np.abs(rawp)).round(4),np.round(tfull,3))
