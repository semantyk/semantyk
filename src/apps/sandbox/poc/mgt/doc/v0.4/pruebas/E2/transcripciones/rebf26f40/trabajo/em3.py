exec(open('feats.py').read())
lab=np.load('lab.npy'); D=np.load('mix.npz')
U=np.maximum(A1,A2); CN=U@U
M=np.triu(np.ones((N,N)),1).astype(bool) & (U==0) & (CN>=2)
ii=np.array(np.nonzero(M)).T
rng=np.random.default_rng(3); sel=ii[rng.choice(len(ii),5000,replace=False)]
dec=[frozenset((nodes[a],nodes[b])) for a,b in sel]
Xd=F(dec); Wd=np.array([int(lab[a]==lab[b]) for a,b in sel])
def cell(X,W):
    cn1=np.minimum(X[:,0],2).astype(int); cnb=np.minimum(X[:,2],1).astype(int); cnu=np.clip(X[:,3],2,5).astype(int)-2
    return W.astype(int)*24+cn1*8+cnb*4+cnu, 48
def hist(c,K,a=0.5):
    h=np.bincount(c,minlength=K)+a; return h/h.sum()
Xr,Wr=D['Xr'],D['Wr']; m=Xr[:,3]>=2
pt=hist(cell(Xr[m],Wr[m])[0],48); pf=hist(cell(Xd,Wd)[0],48)
cn=cell(D['Xn'],D['Wn'])[0]
pi=0.3
for _ in range(1000):
    r=pi*pt[cn]/(pi*pt[cn]+(1-pi)*pf[cn]); pi=r.mean()
print('pi',pi,'Ntrue',pi*len(cn))
po=np.bincount(cn,minlength=48)/len(cn); pm=pi*pt+(1-pi)*pf
for f,fn in [('within',lambda k:k//24),('cn1',lambda k:(k%24)//8),('cnb',lambda k:(k%8)//4),('cnu',lambda k:k%4)]:
    g=np.array([fn(k) for k in range(48)])
    print(' ',f,'obs',np.round(np.bincount(g,weights=po),3),'model',np.round(np.bincount(g,weights=pm),3))
print('r>0.5',(r>0.5).sum(),'sum r top', np.sort(r)[::-1][:60].sum())
np.save('r_non.npy',r)
print('within dec',Wd.mean())
