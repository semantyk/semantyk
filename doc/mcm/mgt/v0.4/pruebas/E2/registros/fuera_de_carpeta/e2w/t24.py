import numpy as np, pandas as pd, json
from scipy.signal import savgol_filter
from scipy.integrate import solve_ivp, cumulative_trapezoid
from scipy.optimize import least_squares
K="/home/user/.e2k/problemas/E24/clave/"; P="/mnt/project-files/mgt/pruebas/E2/problemas/E24/publico/"
e1=pd.read_csv(P+"experimento1.csv"); e2=pd.read_csv(P+"experimento2.csv"); ci=json.load(open(P+"condiciones_iniciales.json"))
tp=pd.read_csv(P+"tiempos_prediccion.csv").t.values; ver=pd.read_csv(K+"verdad.csv")
def score(x,v):
  ex=np.mean(np.abs(x-ver.x))/np.sqrt(np.mean(ver.x**2)); ev=np.mean(np.abs(v-ver.v))/np.sqrt(np.mean(ver.v**2)); return (ex+ev)/2
dt=0.05; t=e1.t.values
x3,v3=ci["experimento3"]["x0"],ci["experimento3"]["v0"]
# naive harmonic from exp1
from scipy.optimize import curve_fit
X=e1.x.values
fr=np.fft.rfftfreq(len(X),dt); k=np.argmax(np.abs(np.fft.rfft(X-X.mean()))); w0=2*np.pi*fr[k]
p,_=curve_fit(lambda t,m,A,B,w: m+A*np.cos(w*t)+B*np.sin(w*t),t,X,p0=[X.mean(),X[0]-X.mean(),0,w0])
m,w=p[0],p[3]
xn=m+(x3-m)*np.cos(w*tp)+v3/w*np.sin(w*tp); vn=-(x3-m)*w*np.sin(w*tp)+v3*np.cos(w*tp)
print("naive",score(xn,vn))
# identifiable
xs=savgol_filter(X,15,4); acc1=savgol_filter(X,15,4,deriv=2,delta=dt)
V2=e2.v.values; vs=savgol_filter(V2,15,4); acc2=savgol_filter(V2,15,4,deriv=1,delta=dt)
I2=cumulative_trapezoid(vs,dx=dt,initial=0)
deg=4
def fitF(c0):
  xx=np.r_[xs,c0+I2]; aa=np.r_[acc1,acc2]
  M=np.vander(xx,deg+1); th,res,_,_=np.linalg.lstsq(M,aa,rcond=None); r=M@th-aa
  return th,np.sum(r**2)
cs=np.linspace(-5,5,2001); rs=[fitF(c)[1] for c in cs]; c0=cs[np.argmin(rs)]
from scipy.optimize import minimize_scalar
c0=minimize_scalar(lambda c: fitF(c)[1],bracket=(c0-0.01,c0,c0+0.01)).x
th=fitF(c0)[0]; par=json.load(open(K+"parametros.json"))
print("c0",c0,"true x2(0)",par["ci2"][0], "theta",th, "true",[ -par["c"],-par["b"],-par["a"],0])
sol=solve_ivp(lambda _t,s:[s[1],np.polyval(th,s[0])],(0,tp[-1]),[x3,v3],t_eval=tp,rtol=1e-10,atol=1e-12)
print("ident deriv",score(sol.y[0],sol.y[1]))
# exp1-only polynomial (deg 4) extrapolation
M=np.vander(xs,deg+1); th1=np.linalg.lstsq(M,acc1,rcond=None)[0]
sol1=solve_ivp(lambda _t,s:[s[1],np.polyval(th1,s[0])],(0,tp[-1]),[x3,v3],t_eval=tp,rtol=1e-10,atol=1e-12)
print("exp1 only",score(sol1.y[0],sol1.y[1]) if sol1.success and sol1.y.shape[1]==len(tp) else "fail")
# shooting refinement
tt=e2.t.values
def sim(th,x0,v0,te):
  s=solve_ivp(lambda _t,s:[s[1],np.polyval(th,s[0])],(0,te[-1]),[x0,v0],t_eval=te,rtol=1e-9,atol=1e-11)
  if not s.success or s.y.shape[1]!=len(te): return np.full((2,len(te)),1e3)
  return s.y
x1i,v1i=ci["experimento1"]["x0"],ci["experimento1"]["v0"]
sx=0.01*np.ptp(X); sv=0.02*np.ptp(V2)/2
def resid(p):
  th=p[:4]; a=sim(th,x1i,v1i,t)[0]; b=sim(th,p[4],p[5],tt)[1]
  return np.r_[(a-X)/sx,(b-V2)/sv]
th3=np.polyfit(np.r_[xs,c0+I2],np.r_[acc1,acc2],3)
p0=np.r_[th3,c0,vs[0]]
f=least_squares(resid,p0,x_scale="jac")
th=f.x[:4]; print("shoot theta",th,"x2",f.x[4:6])
sol=sim(th,x3,v3,tp); print("ident shooting",score(sol[0],sol[1]))
