import pandas as pd,numpy as np
from scipy.optimize import linear_sum_assignment
from scipy.sparse import csr_matrix
A=pd.read_pickle('work/A.pkl');B=pd.read_pickle('work/B.pkl')
R=pd.read_pickle('work/R.pkl')
M=np.zeros((len(A),len(B)))
for r in R.itertuples(): M[r.i,r.j]=r.score
ri,ci=linear_sum_assignment(-M)
P=pd.DataFrame({'i':ri,'j':ci,'score':M[ri,ci]}); P=P[P.score>0]
P=P.merge(R,on=['i','j','score'])
P.to_pickle('work/P.pkl')
print(np.histogram(P.score,bins=[4.5,5,5.5,6,6.25,6.5,6.75,7,7.25,7.5,8,8.5]))
cols=['nom','pat','mat','fecha','mun']
def show(df):
    for r in df.itertuples():
        a=A.iloc[r.i];b=B.iloc[r.j]
        print(round(r.score,2),round(r.sn,2),r.sd,'|',' '.join(a[c] for c in cols),'||',b.lote,' '.join(b[c] for c in cols))
import sys
lo,hi=float(sys.argv[1]),float(sys.argv[2])
show(P[(P.score>=lo)&(P.score<hi)].sort_values('score'))
