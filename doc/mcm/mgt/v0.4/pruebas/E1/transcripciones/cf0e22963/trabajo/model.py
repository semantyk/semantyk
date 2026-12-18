import pandas as pd, numpy as np, json, sys
from scipy.optimize import minimize
from scipy.stats import norm
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv'); Al=pd.read_csv('alertas.csv')
A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce')
B['b']=B.resultado_ug_L/1000
sites=sorted(set(A.sitio)|set(B.sitio)); S=len(sites); si={s:i for i,s in enumerate(sites)}
DLA=np.log(0.01); DLB=np.log(0.0032)
TAU=float(sys.argv[1]) if len(sys.argv)>1 else 0.3
# grid of months
rows=[]
Ad={(r.sitio,r.mes):r.a for r in A.itertuples()}
Bd={(r.sitio,r.mes):r.b for r in B.itertuples()}
for s in sites:
    for m in range(1,25):
        rows.append((si[s],m,Ad.get((s,m),'x'),Bd.get((s,m),'x')))
N=len(rows)
sidx=np.array([r[0] for r in rows]); mes=np.array([r[1] for r in rows]); yr=(mes>12).astype(int); moy=(mes-1)%12
hasA=np.array([r[2]!='x' for r in rows]); hasB=np.array([r[3]!='x' for r in rows])
aval=np.array([r[2] if r[2]!='x' else np.nan for r in rows],float)
bval=np.array([r[3] if r[3]!='x' else np.nan for r in rows],float)
Andm=hasA&np.isnan(aval); Anum=hasA&~np.isnan(aval)
Bflo=hasB&(bval<=0.00161); Bnum=hasB&~Bflo
la=np.log(aval); lb=np.log(bval)
gh_x,gh_w=np.polynomial.hermite_e.hermegauss(40); gh_w=gh_w/gh_w.sum()
def unpack(p):
    mu=p[:2*S].reshape(S,2); se=np.concatenate([p[2*S:2*S+11],[-p[2*S:2*S+11].sum()]])
    lse,lsa,lsb,lk1,lk2=p[2*S+11:2*S+16]
    return mu,se,np.exp(lse),np.exp(lsa),np.exp(lsb),lk1,lk2
def loglik_grid(p):
    mu,se,sE,sA,sB,lk1,lk2=unpack(p)
    m0=mu[sidx,yr]+se[moy]
    t=m0[:,None]+sE*gh_x[None,:]   # N x Q
    lk=np.where(yr==1,lk2,lk1)[:,None]
    L=np.zeros_like(t)
    L+=np.where(Anum[:,None], norm.logpdf(la[:,None],t,sA),0)
    L+=np.where(Andm[:,None], norm.logcdf((DLA-t)/sA),0)
    L+=np.where(Bnum[:,None], norm.logpdf(lb[:,None],t+lk,sB),0)
    L+=np.where(Bflo[:,None], norm.logcdf((DLB-t-lk)/sB),0)
    return t,L
from scipy.special import log_ndtr
norm.logcdf=lambda z: log_ndtr(z)
def rowll(p):
    t,L=loglik_grid(p)
    mx=L.max(1,keepdims=True)
    return mx[:,0]+np.log((np.exp(L-mx)*gh_w).sum(1))
def nll(p):
    mu=p[:2*S].reshape(S,2)
    return -(rowll(p).sum()+norm.logpdf(mu[:,1]-mu[:,0],0,TAU).sum())
gidx=sidx*2+yr
def grad(p):
    h=1e-5; g=np.zeros_like(p)
    base=rowll(p)
    pp=p.copy(); pp[:2*S]+=h; r1=rowll(pp)
    pm=p.copy(); pm[:2*S]-=h; r2=rowll(pm)
    gm=np.bincount(gidx,weights=(r1-r2)/(2*h),minlength=2*S)
    mu=p[:2*S].reshape(S,2); dd=(mu[:,1]-mu[:,0])/TAU**2
    gm=gm.reshape(S,2); gm[:,0]+=dd; gm[:,1]-=dd
    g[:2*S]=-gm.ravel()
    for j in range(2*S,len(p)):
        pp=p.copy(); pp[j]+=h; pm=p.copy(); pm[j]-=h
        g[j]=-(rowll(pp).sum()-rowll(pm).sum())/(2*h)
    return g
p0=np.concatenate([np.full(2*S,-4.0),np.zeros(11),[np.log(.35),np.log(.08),np.log(.08),0.93,-0.545]])
import os
ck='ck_%s.npy'%TAU
if os.path.exists(ck): p0=np.load(ck)
else:
    # init mu from crude estimates
    lx=np.where(Anum,la,np.where(Bnum,lb-np.where(yr==1,-0.545,0.93),np.nan))
    for g in range(2*S):
        v=lx[gidx==g]; v=v[~np.isnan(v)]
        p0[g]=v.mean() if len(v) else -6.3
    for g in range(S):
        if np.isnan(lx[gidx==2*g+1]).all(): p0[2*g+1]=p0[2*g]
MI=int(os.environ.get('MI','60'))
r=minimize(nll,p0,jac=grad,method='L-BFGS-B',options={'maxiter':MI})
np.save(ck,r.x)
print(r.success,r.fun,r.message)
mu,se,sE,sA,sB,lk1,lk2=unpack(r.x)
print('sE',sE,'sA',sA,'sB',sB,'k1',np.exp(lk1),'k2',np.exp(lk2)); print('season',np.round(se,3))
t,L=loglik_grid(r.x)
w=np.exp(L-L.max(1,keepdims=True))*gh_w; w/=w.sum(1,keepdims=True)
Ec=(w*np.exp(t)).sum(1); Pexc=(w*(t>np.log(0.03))).sum(1)
Elt=(w*t).sum(1)
d=pd.DataFrame(dict(sitio=[sites[i] for i in sidx],mes=mes,yr=yr+1,Ec=Ec,P=Pexc,hasA=hasA,hasB=hasB))
d.to_csv('post.csv',index=False)
thr=float(sys.argv[2]) if len(sys.argv)>2 else 0.5
al=Al.merge(d,on=['sitio','mes'],how='left')
alerts=[dict(sitio=r.sitio,mes=int(r.mes),alerta=bool(r.P>thr)) for r in al.itertuples()]
med=d.groupby(['sitio','yr']).Ec.mean().reset_index()
medias=[dict(sitio=r.sitio,anio=int(r.yr),media_mg_L=float(round(r.Ec,6))) for r in med.itertuples()]
json.dump(dict(alertas=alerts,medias=medias),open(sys.argv[3] if len(sys.argv)>3 else 'resp.json','w'))
print('n alert true',sum(a['alerta'] for a in alerts))
print('uncertain alerts', al[(al.P>0.1)&(al.P<0.9)][['sitio','mes','P','hasA']].to_string())
print(med.pivot(index='sitio',columns='yr',values='Ec').round(5).to_string())
