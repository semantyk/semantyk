import numpy as np, pandas as pd, sys
exec(open('common.py').read())
rng=np.random.default_rng(1)
sig=float(sys.argv[1]) if len(sys.argv)>1 else 0.4
W=popW()
def p_of(th):
    mu,a2,a3,s2,i2,i3=th
    L=[]
    for a,s in cells:
        v=mu+{'joven':0,'media':a2,'mayor':a3}[a]+{'leve':0,'grave':s2}[s]
        if s=='grave': v+={'joven':0,'media':i2,'mayor':i3}[a]
        L.append(v)
    return 1/(1+np.exp(-np.array(L)))
def logpost(th,obs):
    p=p_of(th); ll=0
    for w,N,R in obs:
        q=w@p/N; ll+=R*np.log(q)+(N-R)*np.log(1-q)
    ll+= -0.5*(th[4]**2+th[5]**2)/sig**2 - 0.5*np.sum(th[:4]**2)/9
    return ll
samples={}
for t in [0,1]:
    obs=getobs(t)
    th=np.zeros(6); lp=logpost(th,obs); S=[]
    step=np.array([0.03,0.04,0.05,0.04,0.1,0.1])
    acc=0
    for it in range(60000):
        prop=th+rng.normal(size=6)*step
        lq=logpost(prop,obs)
        if np.log(rng.random())<lq-lp: th,lp=prop,lq; acc+=1
        if it>10000 and it%10==0: S.append(p_of(th))
    print('t',t,'acc',acc/60000, np.round(np.mean(S,0),4), np.round(np.std(S,0),4))
    samples[t]=np.array(S)
m=min(len(samples[0]),len(samples[1]))
tau=samples[1][:m]-samples[0][rng.permutation(m)]
E=tau@W.T
print('mean',np.round(E.mean(0),4)); print('sd  ',np.round(E.std(0),4))
np.save(f'post_{sig}.npy',np.array([E.mean(0),E.std(0)]))
