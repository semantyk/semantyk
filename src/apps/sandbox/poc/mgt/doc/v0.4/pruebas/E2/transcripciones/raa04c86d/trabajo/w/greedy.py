import sys;sys.path.insert(0,'/tmp/e2/raa04c86d/w')
from em import *
init=[('A01','B07'),('A01','B12'),('A02','B03'),('A02','B11'),('A03','B04'),('A04','B06'),('A05','B05'),('A05','B09'),('A06','B15'),('A07','B14'),('A08','B02'),('A09','B01'),('A10','B01'),('A11','B08'),('A12','B02'),('A02','B10'),('A03','B13')]
S=np.zeros_like(O,bool)
for a,b in init:S[A.index(a),B.index(b)]=True
ll,ea,eb,T,E=em(S,600)
print('init',ll,ea,eb)
while True:
    res=[]
    for i in range(nA):
        for j in range(nB):
            if S[i,j]:continue
            S2=S.copy();S2[i,j]=True
            res.append((em(S2,150,ea,eb)[0]-ll,A[i],B[j],int(O[i,j]),round(E[i,j],1)))
    res.sort(reverse=True);print(res[:6])
    if res[0][0]>4:
        S[A.index(res[0][1]),B.index(res[0][2])]=True
        ll,ea,eb,T,E=em(S,600,ea,eb);print('add',res[0][1:3],ll,ea,eb)
    else:break
print('removal')
for i,j in np.argwhere(S):
    S2=S.copy();S2[i,j]=False
    if S2[i].any() and S2[:,j].any():
        print(A[i],B[j],round(ll-em(S2,300,ea,eb)[0],1),int(O[i,j]),round(T[i,j]*N,1))
np.save('/tmp/e2/raa04c86d/w/S.npy',S)
pd.set_option('display.width',250);pd.set_option('display.max_columns',30)
print(pd.DataFrame(np.round(T*N,1),index=A,columns=B))
print(pd.DataFrame(np.round((O-E)/np.sqrt(E),1),index=A,columns=B))
