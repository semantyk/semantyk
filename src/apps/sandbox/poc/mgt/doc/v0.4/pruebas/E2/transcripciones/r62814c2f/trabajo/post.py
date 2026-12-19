import pickle,numpy as np
exec(open('lr.py').read().split("T=np.vstack")[0])
X=pickle.load(open('Xcf.pkl','rb'));groups,F=pickle.load(open('F.pkl','rb'))
T=np.vstack([X['both'],X['E1only']]);FT=np.vstack([F['both'],F['E1only']])
def cv(X0,X1,K=5,seed=0,lam=1.0):
    r=np.random.RandomState(seed);f0=r.randint(K,size=len(X0));f1=r.randint(K,size=len(X1))
    s0=np.zeros(len(X0));s1=np.zeros(len(X1))
    for k in range(K):
        sc=fit(X0[f0!=k],X1[f1!=k],lam);s0[f0==k]=sc(X0[f0==k]);s1[f1==k]=sc(X1[f1==k])
    return s0,s1
def binpost(s0,s1,pi,nb=15):
    # P(true|s) for mixture points = pi*fT/fM, via quantile bins of s1, monotone
    qs=np.quantile(np.r_[s0,s1],np.linspace(0,1,nb+1));qs[0]-=1;qs[-1]+=1
    b0=np.digitize(s0,qs)-1;b1=np.digitize(s1,qs)-1
    fT=np.bincount(b0,minlength=nb)/len(s0)+1e-6;fM=np.bincount(b1,minlength=nb)/len(s1)+1e-6
    p=np.minimum(1,pi*fT/fM)
    # enforce monotone decreasing in s (higher s = more mixture-like)
    p=np.minimum.accumulate(p)  # bins sorted by s ascending
    return p[b1],p,fT,fM
def piest(s0,s1):
    out=[]
    for q in [.1,.15,.2,.25]:
        th=np.quantile(s0,q);out.append(np.mean(s1<=th)/q)
    return out
# E2only
s0,s1=cv(T,X['E2only'])
pi=piest(s0,s1);print('pi E2',np.round(pi,3))
# neither: condition true on cnH(full)>=2
mask=FT[:,0]>=2
s0n,s1n=cv(T[mask],X['neither'])
pin=piest(s0n,s1n);print('pi neither',np.round(pin,3))
from scipy.stats import rankdata
for a,b in [(s0,s1),(s0n,s1n)]:
    r=rankdata(np.r_[a,b]);print('auc',(r[len(a):].sum()-len(b)*(len(b)+1)/2)/(len(a)*len(b)))
pickle.dump((s0,s1,s0n,s1n),open('s2.pkl','wb'))
