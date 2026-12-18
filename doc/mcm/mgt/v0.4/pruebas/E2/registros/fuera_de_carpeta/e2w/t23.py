import numpy as np, pandas as pd, json
from scipy.optimize import least_squares
from scipy.signal import lfilter
K="/home/user/.e2k/problemas/E23/clave/"; P="/mnt/project-files/mgt/pruebas/E2/problemas/E23/publico/"
tr=pd.read_csv(P+"entrenamiento.csv"); te=pd.read_csv(P+"prueba.csv"); real=pd.read_csv(K+"prueba_real.csv").y.values
def ebar(pred): return np.mean(np.abs(pred-real))/np.mean(np.abs(real))
L=30
def lagmat(u):
  return np.column_stack([np.r_[np.zeros(k),u[:len(u)-k]] for k in range(L)])
Xtr=np.vstack([lagmat(g.u.values) for _,g in tr.groupby("registro")]); ytr=tr.y.values
Xte=np.vstack([lagmat(g.u.values) for _,g in te.groupby("registro")])
w=np.linalg.lstsq(Xtr,ytr,rcond=None)[0]
print("naive FIR lin", ebar(Xte@w))
# Wiener FIR + tanh
def res(t):
  S=np.exp(t[0]); z=Xtr@t[1:]; return S*np.tanh(z/S)-ytr
t0=np.r_[np.log(np.abs(ytr).max()*1.5),w]
f=least_squares(res,t0); S=np.exp(f.x[0]); pred=S*np.tanh(Xte@f.x[1:]/S); print("wiener tanh",ebar(pred),S, np.sqrt(np.mean(f.fun**2)))
# Wiener algebraic p free
def res2(t):
  S=np.exp(t[0]);p=np.exp(t[1]); z=Xtr@t[2:]; v=z/S; return S*v/(1+np.abs(v)**p)**(1/p)-ytr
f2=least_squares(res2,np.r_[f.x[0],np.log(2),f.x[1:]]); S2=np.exp(f2.x[0]);p2=np.exp(f2.x[1]); v=Xte@f2.x[2:]/S2
print("wiener alg p",ebar(S2*v/(1+np.abs(v)**p2)**(1/p2)),S2,p2, np.sqrt(np.mean(f2.fun**2)))
# cubic poly
def res3(t):
  z=Xtr@t[2:]; return z+t[0]*z**2+t[1]*z**3-ytr
f3=least_squares(res3,np.r_[0,0,w]); z=Xte@f3.x[2:]; print("wiener cubic",ebar(z+f3.x[0]*z**2+f3.x[1]*z**3))
