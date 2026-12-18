import pickle,numpy as np,sys
import sys
exec(open('post.py').read().split("# E2only")[0].replace("X=pickle.load(open('Xcf.pkl','rb'))","X=pickle.load(open(sys.argv[3],'rb'))"))
X=pickle.load(open(sys.argv[3],'rb'))
pi=float(sys.argv[1]) if len(sys.argv)>1 else 0.41
# average scores over several CV seeds
S0=[];S1=[]
for sd in range(5):
    a,b=cv(T,X['E2only'],seed=sd);S0.append(a);S1.append(b)
s0=np.mean(S0,0);s1=np.mean(S1,0)
q,p,fT,fM=binpost(s0,s1,pi,nb=20)
print('bin posts',np.round(p,2))
print('sum q',q.sum())
qq=np.r_[np.ones(229),q]
o=np.argsort(-qq);cs=np.cumsum(qq[o]);k=np.arange(1,len(qq)+1);tot=qq.sum()
ef1=2*cs/(k+tot);kb=ef1.argmax()+1;print('k',kb,'EF1',ef1.max(),'thr q',qq[o][kb-1])
sel=[groups['E1only'][i] for i in range(229)]+[groups['E2only'][i] for i in np.where(q>=qq[o][kb-1])[0]]
import csv
with open(sys.argv[2] if len(sys.argv)>2 else 'r1.csv','w') as f:
    w=csv.writer(f);w.writerow(['u','v'])
    for e in sel: w.writerow(sorted(e))
print(len(sel))
pickle.dump((s0,s1,q),open(sys.argv[4],'wb'))
from scipy.stats import rankdata
r=rankdata(np.r_[s0,s1]);print('auc',(r[len(s0):].sum()-len(s1)*(len(s1)+1)/2)/(len(s0)*len(s1)),'pi',np.round(piest(s0,s1),3))
