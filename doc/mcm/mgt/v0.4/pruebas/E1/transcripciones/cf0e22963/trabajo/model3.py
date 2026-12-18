import pandas as pd, numpy as np, json, sys, os
from scipy.optimize import minimize
from scipy.special import log_ndtr
A=pd.read_csv('lab_A.csv'); B=pd.read_csv('lab_B.csv'); Al=pd.read_csv('alertas.csv')
A['a']=pd.to_numeric(A.resultado_mg_L,errors='coerce'); B['b']=B.resultado_ug_L/1000
sites=sorted(set(A.sitio)|set(B.sitio)); S=len(sites); si={s:i for i,s in enumerate(sites)}
DLA=np.log(0.01); DLB=np.log(0.0032)
TIE=int(os.environ.get('TIE','0'))
TAU=float(os.environ.get('TAU','0.3')); HS=float(os.environ.get('HS','0.25'))
Ad={(r.sitio,r.mes):r.a for r in A.itertuples()}; Bd={(r.sitio,r.mes):r.b for r in B.itertuples()}
rows=[(si[s],m,Ad.get((s,m),'x'),Bd.get((s,m),'x')) for s in sites for m in range(1,25)]
sidx=np.array([r[0] for r in rows]); mes=np.array([r[1] for r in rows]); yr=(mes>12).astype(int)
hasA=np.array([r[2]!='x' for r in rows]); hasB=np.array([r[3]!='x' for r in rows])
aval=np.array([r[2] if r[2]!='x' else np.nan for r in rows],float); bval=np.array([r[3] if r[3]!='x' else np.nan for r in rows],float)
Andm=hasA&np.isnan(aval); Anum=hasA&~np.isnan(aval); Bflo=hasB&(bval<=0.00161); Bnum=hasB&~Bflo
la=np.where(Anum,np.log(np.where(Anum,aval,1)),0); lb=np.where(Bnum,np.log(np.where(Bnum,bval,1)),0)
ang=2*np.pi*mes/12; C1=np.cos(ang); S1=np.sin(ang); C2=np.cos(2*ang); S2=np.sin(2*ang)
gh_x,gh_w=np.polynomial.hermite_e.hermegauss(40); gh_w=gh_w/gh_w.sum()
gidx=sidx*2+yr
# params: mu(2S), a(S), b(S), a0,b0, c2,d2 (common 2nd harmonic), lsE,lsA,lsB,lk1,lk2
nG=9
def unpack(p):
    mu=p[:2*S].reshape(S,2); a=p[2*S:3*S]; b=p[3*S:4*S]; g=p[4*S:]
    return mu,a,b,g
def rowll(p):
    mu,a,b,g=unpack(p); a0,b0,c2,d2,lsE,lsA,lsB,lk1,lk2=g
    if TIE: lsB=lsA
    sE,sA,sB=np.exp([lsE,lsA,lsB])
    m0=mu[sidx,yr]+a[sidx]*C1+b[sidx]*S1+c2*C2+d2*S2
    lk=np.where(yr==1,lk2,lk1)
    wA=Anum/sA**2; wB=Bnum/sB**2; w0=1/sE**2
    yB=lb-lk
    P=w0+wA+wB; c=(w0*m0+wA*la+wB*yB)/P
    logZ=-np.log(sE)-0.5*np.log(P)-0.5*(w0*m0**2+wA*la**2+wB*yB**2-P*c**2)-Anum*np.log(sA)-Bnum*np.log(sB)
    t=c[:,None]+gh_x[None,:]/np.sqrt(P)[:,None]
    L=np.where(Andm[:,None], log_ndtr((DLA-t)/sA),0)
    L=L+np.where(Bflo[:,None], log_ndtr((DLB-t-lk[:,None])/sB),0)
    mx=L.max(1,keepdims=True)
    return logZ+mx[:,0]+np.log((np.exp(L-mx)*gh_w).sum(1)), t, L
def prior(p):
    mu,a,b,g=unpack(p)
    return (-0.5*((mu[:,1]-mu[:,0])/TAU)**2).sum()-0.5*(((a-g[0])/HS)**2).sum()-0.5*(((b-g[1])/HS)**2).sum()
def nll(p): return -(rowll(p)[0].sum()+prior(p))
def grad(p):
    h=1e-5; G=np.zeros_like(p)
    def blockfd(sl,idxmap,n):
        pp=p.copy(); pp[sl]+=h; pm=p.copy(); pm[sl]-=h
        r1=rowll(pp)[0]; r2=rowll(pm)[0]
        return np.bincount(idxmap,weights=(r1-r2)/(2*h),minlength=n)
    G[:2*S]=blockfd(slice(0,2*S),gidx,2*S)
    G[2*S:3*S]=blockfd(slice(2*S,3*S),sidx,S)
    G[3*S:4*S]=blockfd(slice(3*S,4*S),sidx,S)
    for j in range(4*S,len(p)):
        pp=p.copy(); pp[j]+=h; pm=p.copy(); pm[j]-=h
        G[j]=(rowll(pp)[0].sum()-rowll(pm)[0].sum())/(2*h)
    # prior grad analytic
    mu,a,b,g=unpack(p)
    dd=(mu[:,1]-mu[:,0])/TAU**2
    G[0:2*S:2]+=dd; G[1:2*S:2]-=dd
    G[2*S:3*S]-=(a-g[0])/HS**2; G[3*S:4*S]-=(b-g[1])/HS**2
    G[4*S]+=((a-g[0])/HS**2).sum(); G[4*S+1]+=((b-g[1])/HS**2).sum()
    return -G
ck='ck4_%s_%s_%d.npy'%(TAU,HS,TIE)
if not os.path.exists(ck) and os.path.exists('ck3_%s_%s.npy'%(TAU,HS)): np.save(ck,np.load('ck3_%s_%s.npy'%(TAU,HS)))
if TIE and not os.path.exists(ck):
    q=np.load('ck4_%s_%s.npy'%(TAU,HS)); q[4*S+5]=np.log(0.085); q[4*S+6]=np.log(0.085); np.save(ck,q)
if os.path.exists(ck): p0=np.load(ck)
else:
    p1=np.load('ck_0.3.npy'); p0=np.concatenate([p1[:2*S],np.zeros(2*S),[-0.0,-0.3,0,0],[np.log(0.3),np.log(0.085),np.log(0.085),0.953,-0.528]])
    k1,k2=0.953,-0.528
    lx=np.where(Anum,la,np.where(Bnum,lb-np.where(yr==1,k2,k1),np.nan))
    for si_ in range(S):
        ii=(sidx==si_)&~np.isnan(lx)
        if ii.sum()>=12:
            X=np.column_stack([yr[ii]==0,yr[ii]==1,C1[ii],S1[ii]]).astype(float)
            c=np.linalg.lstsq(X,lx[ii],rcond=None)[0]
            p0[2*si_],p0[2*si_+1],p0[2*S+si_],p0[3*S+si_]=c
        else:
            p0[2*S+si_],p0[3*S+si_]=0,-0.3
r=minimize(nll,p0,jac=grad,method='L-BFGS-B',options={'maxiter':int(os.environ.get('MI','80'))})
np.save(ck,r.x); print(r.message,r.fun,r.nit)
mu,a,b,g=unpack(r.x); print('glob',np.round(g,3),'sE sA sB',np.exp(g[4:7]),'k',np.exp(g[7:]))
print('amp',np.round(np.hypot(a,b),2)); print('phase',np.round(np.degrees(np.arctan2(b,a))))
_,t,L=rowll(r.x)
w=np.exp(L-L.max(1,keepdims=True))*gh_w; w/=w.sum(1,keepdims=True)
Ec=(w*np.exp(t)).sum(1); Et=(w*t).sum(1); Vt=(w*t**2).sum(1)-Et**2
from scipy.stats import norm as _n
P=1-_n.cdf((np.log(0.03)-Et)/np.sqrt(Vt))
d=pd.DataFrame(dict(sitio=[sites[i] for i in sidx],mes=mes,yr=yr+1,Ec=Ec,P=P,hasA=hasA,hasB=hasB))
d.to_csv(os.environ.get('OUT','post4.csv'),index=False)
