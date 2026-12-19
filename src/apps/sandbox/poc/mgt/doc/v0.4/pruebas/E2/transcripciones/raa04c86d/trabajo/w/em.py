import pandas as pd, numpy as np, sys
d=pd.read_csv('/tmp/e2/raa04c86d/objetos.csv');t=pd.crosstab(d.cat_A,d.cat_B)
O=t.values.astype(float);N=O.sum();nA,nB=O.shape
A=list(t.index);B=list(t.columns)
def em(S,it=400,ea=.2,eb=.2):
    T=np.where(S,O+1,0.);T/=T.sum()
    for _ in range(it):
        KA=(1-ea)*np.eye(nA)+ea/nA   # KA[i,a]=P(obs i|true a)
        KB=(1-eb)*np.eye(nB)+eb/nB
        P=KA@T@KB.T
        R=O/P
        Tn=T*(KA.T@R@KB)   # expected counts true
        # noise flags expected: for A: sum over a,i of counts(true a, obs i)*noiseprob
        # counts(true a, obs i)= sum_b,j O_ij/P_ij*KA[i,a]T[a,b]KB[j,b]
        CA=(KA*( (R@KB) @ T.T ))  # [i,a]
        CB=(KB*( (R.T@KA) @ T )) # [j,b]
        nzA=np.where(np.eye(nA)>0,(ea/nA)/((1-ea)+ea/nA),1.)
        nzB=np.where(np.eye(nB)>0,(eb/nB)/((1-eb)+eb/nB),1.)
        ea=(CA*nzA).sum()/N; eb=(CB*nzB).sum()/N
        T=Tn/Tn.sum()
    KA=(1-ea)*np.eye(nA)+ea/nA;KB=(1-eb)*np.eye(nB)+eb/nB
    P=KA@T@KB.T
    return (O*np.log(P)).sum(),ea,eb,T,P*N
if __name__=='__main__':
    S=np.ones_like(O,bool)
    ll,ea,eb,T,E=em(S,2000)
    print('full',ll,ea,eb)
    pd.set_option('display.width',250);pd.set_option('display.max_columns',30)
    print(pd.DataFrame(np.round(T*N,1),index=A,columns=B))
