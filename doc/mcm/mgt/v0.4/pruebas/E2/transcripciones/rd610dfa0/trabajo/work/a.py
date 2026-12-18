import numpy as np, pandas as pd
from scipy.optimize import linprog
d1=pd.read_csv('estudio1_diseno.csv'); d2=pd.read_csv('estudio2_diseno.csv')
r1=pd.read_csv('estudio1_resultados_por_edad.csv'); r2=pd.read_csv('estudio2_resultados_por_severidad.csv')
pop=pd.read_csv('poblaciones_objetivo.csv')
S=[(a,s) for a in ['joven','media','mayor'] for s in ['leve','grave']]
def sys(t):
    A=[];b=[]
    for a in ['joven','media','mayor']:
        row=[ (d1[(d1.edad==e)&(d1.severidad==s)&(d1.tratamiento==t)].n.iloc[0] if e==a else 0) for e,s in S]
        A.append(row); b.append(r1[(r1.edad==a)&(r1.tratamiento==t)].recuperados.iloc[0])
    for sv in ['leve','grave']:
        row=[ (d2[(d2.edad==e)&(d2.severidad==s)&(d2.tratamiento==t)].n.iloc[0] if s==sv else 0) for e,s in S]
        A.append(row); b.append(r2[(r2.severidad==sv)&(r2.tratamiento==t)].recuperados.iloc[0])
    return np.array(A,float),np.array(b,float)
for t in [0,1]:
    A,b=sys(t)
    print('rank',np.linalg.matrix_rank(A))
    x,res,rk,sv=np.linalg.lstsq(A,b,rcond=None)
    u,s_,vt=np.linalg.svd(A); null=vt[-1]
    print('t',t,'minnorm',np.round(x,3),'null',np.round(null/np.abs(null).max(),3))
    # range along null within [0,1]
    lo=-np.inf;hi=np.inf
    for xi,ni in zip(x,null):
        if abs(ni)>1e-12:
            a1=(0-xi)/ni;a2=(1-xi)/ni
            lo=max(lo,min(a1,a2));hi=min(hi,max(a1,a2))
    print('range',lo,hi, 'ends',np.round(x+lo*null,3),np.round(x+hi*null,3))
