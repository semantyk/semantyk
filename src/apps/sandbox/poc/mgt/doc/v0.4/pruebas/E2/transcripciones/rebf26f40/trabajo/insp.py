import numpy as np, collections
D=np.load('mix.npz'); Xn=D['Xn']; Xr=D['Xr']; Xo=D['Xo']
names='cn1 cn2 cnb cnu aa2 jac2 ld1 ld2 mind2 maxd2 rr minr'.split()
for j in [0,1,2,3]:
    print(names[j],'none',np.bincount(Xn[:,j].astype(int))[:10],'ref',np.round(np.bincount(Xr[:,j].astype(int))[:10]/len(Xr)*577).astype(int))
print(collections.Counter(zip(Xn[:,1].astype(int),Xn[:,3].astype(int))).most_common(15))
