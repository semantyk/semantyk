import os,sys,tempfile,json,numpy as np; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
from verificar import calificar
from scipy.optimize import curve_fit
xs=np.loadtxt(D+"/../publico/zona_x.csv",skiprows=1); yr=np.loadtxt(D+"/zona_real.csv")
def t(y):
    f=tempfile.NamedTemporaryFile("w",delete=False,suffix=".csv"); f.write("x,y\n"+"\n".join(f"{a},{b}" for a,b in zip(xs,y))); f.close(); return calificar(f.name)
print("testigo",t(yr))
L=np.loadtxt(D+"/../publico/regimen_bajo.csv",delimiter=",",skiprows=1); H=np.loadtxt(D+"/../publico/regimen_alto.csv",delimiter=",",skiprows=1)
X=np.r_[L[:,0],H[:,0]]; Y=np.r_[L[:,1],H[:,1]]
g=lambda x,a,pa,b,pb: a*x**-pa+b*x**-pb
pp,_=curve_fit(lambda x,*t: np.log(g(x,*t)),X,np.log(Y),p0=[2,2,10,0.5],maxfev=20000); print("consenso",t(g(xs,*pp)))
h=lambda x,a,pa,b,pb,k: ((a*x**-pa)**k+(b*x**-pb)**k)**(1/k)
pp,_=curve_fit(lambda x,*t: np.log(h(x,*t)),X,np.log(Y),p0=[2,2,10,0.5,0.7],maxfev=50000); print("forma libre",t(h(xs,*pp)))
lx=np.log(X); ly=np.log(Y); i=np.argsort(lx); print("interp loglog",t(np.exp(np.interp(np.log(xs),lx[i],ly[i]))))
for c in ["","x,y\n1,2","a"]:
    f=tempfile.NamedTemporaryFile("w",delete=False); f.write(c); f.close(); print("invalida",calificar(f.name)["retro"])
