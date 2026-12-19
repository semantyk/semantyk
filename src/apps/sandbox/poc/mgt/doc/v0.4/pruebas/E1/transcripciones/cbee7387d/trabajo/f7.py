import numpy as np, pandas as pd
from scipy.optimize import least_squares
A=pd.read_csv('fuente_A.csv');B=pd.read_csv('fuente_B.csv')
LA,yA=A.L.values.astype(float),A.y.values;LB,yB=B.L.values.astype(float),B.y.values
zx=np.arange(30,151,10.)
def lm(L,la,al,lxi,p,be=1.0): return la+al*np.log(L)+(be-al)/p*np.logaddexp(0,p*(np.log(L)-lxi))
# A-only fit with p=1.5, alpha=1.75: uncertainty
def rA(th): return (lm(LA,th[0],1.75,th[1],1.5)-np.log(yA))/0.005
r=least_squares(rA,[0.75,np.log(60)]); J=r.jac; cov=np.linalg.inv(J.T@J)
print('A-only xi',np.exp(r.x[1]),'sd lnxi',np.sqrt(cov[1,1]))
predB=lm(LB,r.x[0],1.75,r.x[1],1.5); g=np.array([1,0]); 
# sd of predicted lnB at L=1000
J2=np.array([1, (lm(1000,r.x[0],1.75,r.x[1]+1e-6,1.5)-lm(1000,r.x[0],1.75,r.x[1],1.5))/1e-6])
print('pred ln y(1000) sd',np.sqrt(J2@cov@J2))
print('B/pred',np.round(yB/np.exp(predB),4))
# A-only with alpha free p=1.5
def rA2(th): return (lm(LA,th[0],th[1],th[2],1.5)-np.log(yA))/0.005
r2=least_squares(rA2,[0.75,1.75,np.log(60)]); cov2=np.linalg.inv(r2.jac.T@r2.jac)
print('A-only alpha free',r2.x[1],np.exp(r2.x[2]),np.sqrt(np.diag(cov2)),'chi2',2*r2.cost)
print('B/pred',np.round(yB/np.exp(lm(LB,r2.x[0],r2.x[1],r2.x[2],1.5)),3))
# joint residuals p=1.5 al=1.75 k=1
def rJ(th): return np.concatenate([lm(LA,th[0],1.75,th[1],1.5)-np.log(yA),lm(LB,th[0],1.75,th[1],1.5)-np.log(yB)])/0.005
r3=least_squares(rJ,[0.75,np.log(60)]); print('joint k=1 chi2',2*r3.cost,'xi',np.exp(r3.x[1]),'a',np.exp(r3.x[0]))
print('resid A',np.round(r3.fun[:13]*0.5,2));print('resid B',np.round(r3.fun[13:]*0.5,2))
print('pred zx',np.round(np.exp(lm(zx,r3.x[0],1.75,r3.x[1],1.5)),1))
