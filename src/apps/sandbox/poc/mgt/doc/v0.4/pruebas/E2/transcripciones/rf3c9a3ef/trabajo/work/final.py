import pandas as pd,numpy as np,sys
from scipy.optimize import linear_sum_assignment
A=pd.read_pickle('work/A.pkl');B=pd.read_pickle('work/B.pkl');R=pd.read_pickle('work/R2.pkl')
thr=float(sys.argv[1])
M=np.zeros((len(A),len(B)))
for t in R.itertuples(): M[t.i,t.j]=max(M[t.i,t.j],t.s2-thr+0.01) if t.s2>=thr else M[t.i,t.j]
ri,ci=linear_sum_assignment(-M)
keep=M[ri,ci]>0
P=pd.DataFrame({'i':ri[keep],'j':ci[keep]});P['s2']=M[P.i,P.j]+thr-0.01
P.to_pickle('work/P3.pkl')
out=pd.DataFrame({'id_a':A.id_a.values[P.i],'id_b':B.id_b.values[P.j]})
out.to_csv(sys.argv[2],index=False); print(len(out))
