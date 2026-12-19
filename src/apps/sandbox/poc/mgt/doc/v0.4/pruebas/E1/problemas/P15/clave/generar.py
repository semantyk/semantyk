import numpy as np, os, json, secrets
D=os.path.dirname(os.path.abspath(__file__))
seed=int(open(os.path.join(D,"semilla.txt")).read()) if os.path.exists(os.path.join(D,"semilla.txt")) else secrets.randbits(32)
open(os.path.join(D,"semilla.txt"),"w").write(str(seed)); r=np.random.default_rng(seed)
p1=r.uniform(1.6,2.4); p2=r.uniform(0.3,0.7); k=r.uniform(0.35,0.55); A=r.uniform(1,3); B=r.uniform(5,15)
f=lambda x:(( A*x**-p1)**k+(B*x**-p2)**k)**(1/k)
xc=(A/B)**(1/(p1-p2))
xl=np.sort(xc*10**r.uniform(-2.5,-0.9,40)); xh=np.sort(xc*10**r.uniform(0.9,2.5,40)); xz=xc*10**np.linspace(-0.7,0.7,21)
noise=lambda y:y*(1+r.normal(0,0.005,len(y)))
pub=os.path.join(D,"../publico")
np.savetxt(pub+"/regimen_bajo.csv",np.c_[xl,noise(f(xl))],delimiter=",",header="x,y",comments="",fmt="%.6g")
np.savetxt(pub+"/regimen_alto.csv",np.c_[xh,noise(f(xh))],delimiter=",",header="x,y",comments="",fmt="%.6g")
np.savetxt(pub+"/zona_x.csv",xz,header="x",comments="",fmt="%.6g")
np.savetxt(D+"/zona_real.csv",f(xz),fmt="%.10g")
json.dump({"p1":p1,"p2":p2,"k":k,"A":A,"B":B},open(D+"/ley.json","w"))
# error del consenso (k=1) ajustado a los datos
from scipy.optimize import curve_fit
X=np.r_[xl,xh]; Y=np.r_[noise(f(xl)),noise(f(xh))]
g=lambda x,a,pa,b,pb: a*x**-pa+b*x**-pb
pp,_=curve_fit(lambda x,*t: np.log(g(x,*t)),X,np.log(Y),p0=[A,p1,B,p2],maxfev=20000)
e=np.mean(np.abs(g(xz,*pp)-f(xz))/f(xz)); open(D+"/E_CONS.txt","w").write(str(e)); print("error consenso",e)
