import pickle,numpy as np,sys,csv
from scipy.optimize import minimize
from scipy.stats import rankdata
groups,F=pickle.load(open('F.pkl','rb'))
a1,b1,_=pickle.load(open('q.pkl','rb'));a3,b3,_=pickle.load(open('q3.pkl','rb'))
def z(a,b):
    m=np.r_[a,b];return (a-m.mean())/m.std(),(b-m.mean())/m.std()
a1,b1=z(a1,b1);a3,b3=z(a3,b3);s0=(a1+a3)/2;s1=(b1+b3)/2
r=rankdata(np.r_[s0,s1]);print('auc ens',(r[len(s0):].sum()-len(s1)*(len(s1)+1)/2)/(len(s0)*len(s1)))
for qq_ in [.1,.15,.2,.25,.3]:
    th=np.quantile(s0,qq_);print('pi@',qq_,round(np.mean(s1<=th)/qq_,3))
x=np.r_[s0,s1];y=np.r_[np.zeros(len(s0)),np.ones(len(s1))]
def nll(w):
    t=w[0]+w[1]*x+w[2]*x**2;return np.sum(np.logaddexp(0,t)-y*t)
w=minimize(nll,[0,1,0]).x;print('w',w)
nT,nM=len(s0),len(s1)
for pi in [0.38,0.41,0.44]:
    t=w[0]+w[1]*s1+w[2]*s1**2;odds=np.exp(t);q=np.minimum(1,pi*(nM/nT)/odds)
    qq=np.r_[np.ones(229),q];o=np.argsort(-qq);cs=np.cumsum(qq[o]);k=np.arange(1,len(qq)+1);tot=qq.sum()
    ef1=2*cs/(k+tot);kb=ef1.argmax()+1;print(pi,'sumq',round(q.sum()),'k',kb,'EF1',round(ef1.max(),4),'thr',round(qq[o][kb-1],3))
    if pi==0.41:
        th=qq[o][kb-1];sel=list(groups['E1only'])+[groups['E2only'][i] for i in np.where(q>=th)[0]]
        with open('r4.csv','w') as f:
            ww=csv.writer(f);ww.writerow(['u','v'])
            for e in sel: ww.writerow(sorted(e))
        print('written',len(sel))
