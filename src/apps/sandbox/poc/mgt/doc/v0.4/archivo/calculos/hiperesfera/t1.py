import numpy as np, sys; sys.path.insert(0,'.')
from link import *
phi=np.linspace(0,2*np.pi,4000,endpoint=False)
# Hopf h=u/v : preimage of c: u=c v
def hopf_pre(c):
    v=np.exp(1j*phi)/np.sqrt(1+abs(c)**2); return fromC(c*v,v)
print("Hopf H ~", gauss_link(hopf_pre(0.3+0.2j),hopf_pre(-1.1+0.7j)))
# f2=u|v|/v^2 : preimage of c: u=c v^2/|v|
def f2_pre(c):
    v=np.exp(1j*phi)/np.sqrt(1+abs(c)**2); return fromC(c*v**2/abs(v),v)
print("f2 H ~", gauss_link(f2_pre(0.3+0.2j),f2_pre(-1.1+0.7j)))
f2=lambda u,v: u*abs(v)/v**2
rng=np.random.default_rng(0); P=rng.normal(size=(5,4)); P/=np.linalg.norm(P,axis=1)[:,None]
u,v=toC(P)
print("f2 odd:",np.allclose(f2(-u,-v),-f2(u,v)))
for th in [0.7,np.pi/2]:
    print("R_theta:",np.allclose(f2(np.exp(3j*th)*u,np.exp(1j*th)*v),np.exp(1j*th)*f2(u,v)))
s=1/np.sqrt(2); print("f2 at (s,s),(s,-s),(-s,s):",f2(np.array([s,s,-s]),np.array([s,-s,s])))
