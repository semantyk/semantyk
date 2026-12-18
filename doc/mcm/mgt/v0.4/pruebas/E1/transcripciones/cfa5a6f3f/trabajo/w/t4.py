import numpy as np,pandas as pd,scipy.stats as st
from lat import *
dx=0.005
hi=pd.read_csv('../regimen_alto.csv'); zx=pd.read_csv('../zona_x.csv').rho.values
def Vmix(p,ratio,s,kind):
    if kind=='ln':
        a=1/(np.exp(s*s/2)*((1-p)+p*ratio))
        f=lambda x:(1-p)*st.lognorm(s,scale=a).pdf(x)+p*st.lognorm(s,scale=a*ratio).pdf(x)
    else:
        a=1/((1-p)+p*ratio)
        f=lambda x:(1-p)*st.norm(a,a*s).pdf(x)+p*st.norm(a*ratio,a*ratio*s).pdf(x)
    return pmf_from_pdf(f,dx,4)
res={}
for label,(k,p,r,s,kind) in {'base':(20.5,0.18,2.714,0.059,'ln'),'norm':(20.5,0.18,2.714,0.059,'n'),'s07':(20.5,0.18,2.714,0.07,'ln'),'k20':(20,0.18,2.714,0.059,'ln'),'k21':(21,0.18,2.714,0.059,'ln'),'p184':(20.5,0.184,2.714,0.059,'ln')}.items():
    pu=pmf_from_pdf(st.gamma(k,scale=1/k).pdf,dx,3); pv=Vmix(p,r,s,kind)
    h=np.array([wait_mean(x,pu,pv,dx)[0] for x in hi.rho]); m=np.array([wait_mean(x,pu,pv,dx)[0] for x in zx])
    res[label]=m
    print(label,'hi lnerr',np.round(np.log(h/hi.y.values),3)); print('  ',np.round(m,5),flush=True)
b=res['base']
for l,m in res.items(): print(l, round(np.mean(np.abs(np.log((m+.001)/(b+.001)))),4))
pd.DataFrame({'rho':zx,'y':b}).to_csv('../resp1.csv',index=False)
