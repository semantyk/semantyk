exec(open('feats.py').read())
both=sorted(E1&E2,key=sorted); v2o=sorted(E2-E1,key=sorted); v1o=sorted(E1-E2,key=sorted); non=sorted(C-E1-E2,key=sorted)
Xb=F(both);Xo=F(v2o);X1=F(v1o);Xn=F(non)
np.savez('X.npz',Xb=Xb,Xo=Xo,X1=X1,Xn=Xn)
for i,n in enumerate(names):
    print('%6s both %.3f v2o %.3f v1o %.3f none %.3f'%(n,Xb[:,i].mean(),Xo[:,i].mean(),X1[:,i].mean(),Xn[:,i].mean()))
