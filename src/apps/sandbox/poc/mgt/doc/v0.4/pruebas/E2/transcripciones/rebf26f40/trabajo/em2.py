import numpy as np
exec(open('em.py').read().split("cr,K=")[0])
D=np.load('mix.npz'); Q=np.load('dec.npz')
Xr,Wr=D['Xr'],D['Wr']; m=Xr[:,1]>=1
cr,K=cell(Xr[m],Wr[m]); pt=hist(cr,K)
cn,_=cell(D['Xn'],D['Wn'])
for nm in ['u','d']:
    cd,_=cell(Q['X'+nm],Q['W'+nm]); pf=hist(cd,K)
    pi,r=em(cn,pt,pf); print(nm,'none pi',pi,'Ntrue',pi*len(cn))
    po=np.bincount(cn,minlength=K)/len(cn); pm=pi*pt+(1-pi)*pf
    for f,fn in [('within',lambda k:k//36),('cn1',lambda k:(k%36)//12),('cn2',lambda k:(k%12)//2),('cnb',lambda k:k%2)]:
        g=np.array([fn(k) for k in range(K)])
        print(' ',f,'obs',np.round(np.bincount(g,weights=po),3),'model',np.round(np.bincount(g,weights=pm),3))
    np.save('r_non_%s.npy'%nm,r)
    print(' r>0.5',(r>0.5).sum(),'r>0.3',(r>0.3).sum())
