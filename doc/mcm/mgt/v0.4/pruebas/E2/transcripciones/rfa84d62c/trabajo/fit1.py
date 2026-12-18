import numpy as np,pandas as pd
a=pd.read_csv('entrenamiento.csv')
regs=[g for _,g in a.groupby('registro')]
L=40
def lagmat(u,L):
    X=np.zeros((len(u),L))
    for k in range(L): X[k:,k]=u[:len(u)-k]
    return X
X=np.vstack([lagmat(g.u.values,L) for g in regs]);Y=np.concatenate([g.y.values for g in regs])
h,*_=np.linalg.lstsq(X,Y,rcond=None)
print(np.round(h,3))
z=X@h
r=Y-z;print('lin rel err',np.abs(r).sum()/np.abs(Y).sum())
# bin y vs z
idx=np.argsort(z);zs=z[idx];ys=Y[idx]
for q in np.array_split(np.arange(len(z)),20): print(round(zs[q].mean(),3),round(ys[q].mean(),3))
