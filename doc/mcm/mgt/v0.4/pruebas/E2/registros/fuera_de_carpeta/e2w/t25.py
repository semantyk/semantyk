import numpy as np, pandas as pd
P="/mnt/project-files/mgt/pruebas/E2/problemas/E25/publico/"; K="/home/user/.e2k/problemas/E25/clave/"
A=pd.read_csv(P+"conjunto_A.csv"); B=pd.read_csv(P+"conjunto_B.csv"); pts=pd.read_csv(P+"puntos_prediccion.csv"); ver=pd.read_csv(K+"verdad.csv")
def ebar(pred):
  e={}
  for t in "AB":
    m=ver.terreno==t; e[t]=np.mean(np.abs(pred[m]-ver.y[m]))/np.mean(np.abs(ver.y[m]))
  return e
def loglin(D): M=np.c_[np.ones(len(D)),np.log(D.x),D.z]; return np.linalg.lstsq(M,np.log(D.y),rcond=None)[0]
def plog(th,D): return np.exp(np.c_[np.ones(len(D)),np.log(D.x),D.z]@th)
def lin(D): M=np.c_[np.ones(len(D)),D.x,D.z]; return np.linalg.lstsq(M,D.y,rcond=None)[0]
def plin(th,D): return np.c_[np.ones(len(D)),D.x,D.z]@th
def quad(D): M=np.c_[np.ones(len(D)),D.x,D.z,D.x**2,D.z**2,D.x*D.z]; return np.linalg.lstsq(M,D.y,rcond=None)[0]
def pquad(th,D): return np.c_[np.ones(len(D)),D.x,D.z,D.x**2,D.z**2,D.x*D.z]@th
AB=pd.concat([A,B])
print("global loglin",ebar(plog(loglin(AB),pts)))
print("global lin",ebar(plin(lin(AB),pts)))
print("global quad",ebar(pquad(quad(AB),pts)))
sep=np.where(pts.terreno=="A",plog(loglin(A),pts),plin(lin(B),pts)); print("separate correct",ebar(sep))
sep2=np.where(pts.terreno=="A",pquad(quad(A),pts),pquad(quad(B),pts)); print("separate quad",ebar(sep2))
for nm,D in (("A",A),("B",B)):
  for f,p in ((loglin,plog),(lin,plin),(quad,pquad)):
    r=p(f(D),D)/D.y-1; print(nm,f.__name__,np.std(r))
