import numpy as np, pandas as pd, json
exec(open('/tmp/e2work/a.py').read().split("res={}")[0])
W={pop:np.array([g[(g.edad==a)&(g.severidad==s)].proporcion.item() for a,s in subs]) for pop,g in P.groupby('poblacion')}
ai=np.array([ages.index(x) for x,y in subs]);si=np.array([sevs.index(y) for x,y in subs])
def p_of(th):
    a=th[:3];s=np.r_[0,th[3]];g=np.zeros((3,2));g[1,1]=th[4];g[2,1]=th[5]
    return 1/(1+np.exp(-(a[ai]+s[si]+g[ai,si])))
SG=float(__import__('sys').argv[1])
rng=np.random.default_rng(1)
draws={}
for t in [0,1]:
    A,b,N=build(t)
    def lp(th):
        p=p_of(th);mu=A@p/N
        if np.any(mu<=0)|np.any(mu>=1):return -np.inf
        return np.sum(b*np.log(mu)+(N-b)*np.log(1-mu))-0.5*np.sum(th[4:]**2)/SG**2
    th=np.array([0.3,-0.6,-0.5,-1.4,0,0.]);cur=lp(th)
    # adapt
    S=np.eye(6)*0.01;out=[]
    for it in range(120000):
        prop=th+rng.multivariate_normal(np.zeros(6),S)
        l=lp(prop)
        if np.log(rng.uniform())<l-cur: th,cur=prop,l
        out.append(th.copy())
        if it in (5000,15000,30000):
            S=np.cov(np.array(out[it//2:]).T)*2.38**2/6+1e-8*np.eye(6)
    out=np.array(out[40000::5])
    draws[t]=np.array([p_of(x) for x in out])
n=min(len(draws[0]),len(draws[1]))
d=draws[1][:n]-draws[0][:n]
print('subATE med',np.round(np.median(d,0),4))
res={}
for k,w in W.items():
    e=d@w;res[k]=(float(np.median(e)),float(np.std(e)))
    print(k,np.round(res[k],4))
json.dump(res,open(f'/tmp/e2work/mc_{SG}.json','w'))
