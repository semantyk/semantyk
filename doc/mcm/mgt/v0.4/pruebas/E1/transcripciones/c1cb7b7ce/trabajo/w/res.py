import numpy as np,pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('/tmp/e1/c1cb7b7ce/fuente_A.csv');B=pd.read_csv('/tmp/e1/c1cb7b7ce/fuente_B.csv')
LA,yA=A.L.values.astype(float),A.y.values;LB,yB=B.L.values.astype(float),B.y.values
def f2(L,p):
    a,al,xi,k=np.exp(p[0]),p[1],np.exp(p[2]),np.exp(p[3])
    return a*L**al*(1+(L/xi)**k)**((1-al)/k)
p=np.array([0.903,1.731,4.173,0.416]);c=np.exp(-0.059)
print(np.round(np.log(f2(LA,p)/yA)*100,2))
print(np.round(np.log(c*f2(LB,p)/yB)*100,2))
# B alone fits
for nm,f,p0 in [('lin',lambda L,p:p[0]*L+p[1],[49,-800]),('pow',lambda L,p:np.exp(p[0])*L**p[1],[3.8,1.0]),('LlogL',lambda L,p:L*(p[0]+p[1]*np.log(L)),[40,1])]:
    s=least_squares(lambda q:np.log(f(LB,q)/yB),p0);print(nm,s.x,np.sqrt(2*s.cost/len(LB)))
# A alone: quad poly
for deg in [2,3]:
    q=np.polyfit(LA,yA,deg,w=1/yA);print(deg,q,np.std(np.polyval(q,LA)/yA-1))
