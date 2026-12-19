import numpy as np, pandas as pd
from scipy.optimize import curve_fit
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
LA,yA=A.L.values.astype(float),A.y.values;LB,yB=B.L.values.astype(float),B.y.values
# local exponents
print('A loglog slope',np.polyfit(np.log(LA),np.log(yA),1))
print('B loglog slope',np.polyfit(np.log(LB),np.log(yB),1))
print('B lin fit',np.polyfit(LB,yB,1))
print('B y/L', yB/LB)
def m1(L,a,L0): return a*L**2/(1+L/L0)
def m2(L,a,L0,p): return a*L**2/(1+(L/L0)**p)**(1/p)
def m3(L,a,b,c): return a*L+b*L*np.log(L)+c
def m4(L,a,L0): return a*L0*L*(1-np.exp(-L/L0))*1  # ~a L^2 small
def m5(L,a,b): return a*L*np.log(1+b*L)
for name,m,p0 in [('m1',m1,[2,20]),('m2',m2,[2,20,1]),('m4',m4,[2,20]),('m5',m5,[5,0.5])]:
    try:
        p,_=curve_fit(m,LA,yA,p0=p0,sigma=yA,maxfev=20000)
        r=(m(LA,*p)-yA)/yA
        print(name,p,'rmsA',np.sqrt(np.mean(r**2)),'predB/B',(m(LB,*p)/yB)[[0,8,16]])
    except Exception as e: print(name,e)
