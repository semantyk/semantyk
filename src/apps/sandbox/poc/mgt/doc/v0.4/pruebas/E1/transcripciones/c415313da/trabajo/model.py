import pandas as pd, numpy as np, scipy.optimize as so, scipy.stats as st, json, sys
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv'); Al=pd.read_csv('alertas.csv')
A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce')
sites=sorted(set(A.sitio)|set(B.sitio)); S=len(sites); T=24
si={s:i for i,s in enumerate(sites)}
# arrays: yA (log), cA censored flag; yB raw log mg/L, cB flag
yA=np.full((S,T),np.nan); cA=np.zeros((S,T),bool)
for s,m,v in zip(A.sitio,A.mes,A.a):
    if np.isnan(v): cA[si[s],m-1]=True
    else: yA[si[s],m-1]=np.log(v)
yB=np.full((S,T),np.nan); cB=np.zeros((S,T),bool)
for s,m,v in zip(B.sitio,B.mes,B.resultado_ug_L):
    if v==1.6: cB[si[s],m-1]=True
    else: yB[si[s],m-1]=np.log(v/1000)
yr=np.array([0]*12+[1]*12)
LDA=np.log(0.01); LDB=np.log(0.0032)
def kf_ll(p, mu_all, retmu=False):
    phi=np.tanh(p[0]); tau=np.exp(p[1]); sA=np.exp(p[2]); sB=np.exp(p[3]); lf=np.array([p[4],p[5]])
    ll=0
    for i in range(S):
        mu=mu_all[i]
        m=mu; P=tau**2/(1-phi**2)
        for t in range(T):
            if t>0: m=mu+phi*(m-mu); P=phi**2*P+tau**2
            for y,s in ((yA[i,t],sA),(yB[i,t]-lf[yr[t]],sB)):
                if not np.isnan(y):
                    Sv=P+s**2; v=y-m; ll+=-0.5*(np.log(2*np.pi*Sv)+v*v/Sv)
                    K=P/Sv; m=m+K*v; P=(1-K)*P
    return ll
def f(q): return -kf_ll(q[:6],q[6:])
mu0=np.array([np.nanmean(np.concatenate([yA[i],yB[i]-np.where(yr==0,np.log(2.54),np.log(.581))])) for i in range(S)])
q0=np.concatenate([[np.arctanh(0.6),np.log(0.3),np.log(0.08),np.log(0.08),np.log(2.54),np.log(0.581)],mu0])
r=so.minimize(f,q0,method='L-BFGS-B')
p=r.x; print(r.fun, 'phi',np.tanh(p[0]),'tau',np.exp(p[1]),'sA',np.exp(p[2]),'sB',np.exp(p[3]),'f',np.exp(p[4]),np.exp(p[5]))
np.save('params.npy',r.x)
