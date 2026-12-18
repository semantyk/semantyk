import numpy as np
exec(open('post2.py').read().split('import sys')[0])
th=np.array([20.52496,0.17992,0.76349,0.04494,0.12644])
sc=np.array([0.2,0.003,0.002,0.002,0.008])
def f(x): return tot(th+x*sc)
n=5; Hm=np.zeros((n,n)); e=0.5
f0=f(np.zeros(n))
for i in range(n):
  for j in range(i,n):
    a=np.zeros(n);b=np.zeros(n);a[i]=e;b[j]=e
    Hm[i,j]=Hm[j,i]=(f(a+b)-f(a-b)-f(-a+b)+f(-a-b))/(4*e*e)
C=np.linalg.inv(Hm)*np.outer(sc,sc)
print('sd',np.sqrt(np.diag(C)))
Jz=J[:11]; mz=y0[:11]+Jz@(th-th0)
sz=np.sqrt(np.einsum('ij,jk,ik->i',Jz,C,Jz))
print(np.round(np.exp(mz),5)); print('logsd',np.round(sz,4))
# with high SE inflated x2
