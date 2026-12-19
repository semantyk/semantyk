import numpy as np, pandas as pd, json
A=pd.read_csv("conjunto_A.csv");B=pd.read_csv("conjunto_B.csv");P=pd.read_csv("puntos_prediccion.csv")
from scipy.optimize import least_squares
def fitA(d):
    M=np.c_[np.ones(len(d)),np.log(d.x),d.z]; return np.linalg.lstsq(M,np.log(d.y),rcond=None)[0]
def fitB(d):
    r=least_squares(lambda p:(p[0]+p[1]*d.x+p[2]*d.z)/d.y-1,[-68,17.5,2.2]); return r.x
pa=fitA(A); pb=fitB(B); print(pa,pb)
fa=lambda p,x,z: np.exp(p[0]+p[1]*np.log(x)+p[2]*z)
fb=lambda p,x,z: p[0]+p[1]*x+p[2]*z
PA=P[P.terreno=="A"];PB=P[P.terreno=="B"]
rng=np.random.default_rng(1)
bA=[];bB=[]
for i in range(1000):
    bA.append(fa(fitA(A.sample(60,replace=True,random_state=rng.integers(1e9))),PA.x.values,PA.z.values))
    bB.append(fb(fitB(B.sample(60,replace=True,random_state=rng.integers(1e9))),PB.x.values,PB.z.values))
yA=fa(pa,PA.x.values,PA.z.values); yB=fb(pb,PB.x.values,PB.z.values)
sA=np.std(bA,0); sB=np.std(bB,0)
# add model-form uncertainty ~3% for extrapolation
sA=np.sqrt(sA**2+(0.03*yA)**2); sB=np.sqrt(sB**2+(0.03*yB)**2)
y={};s={}
for i,v,u in zip(PA.id,yA,sA): y[i]=float(v);s[i]=float(u)
for i,v,u in zip(PB.id,yB,sB): y[i]=float(v);s[i]=float(u)
out={"ley_comun":"no","y":y,"sd":s,"nota":"A se ajusta al ruido (~2%) con y=a*x^1.684*exp(0.0415 z), multiplicativo; B con y=17.4x+2.22z-67.8, lineal aditivo (sd ~2%). Formas cruzadas (potencia*exp en B, lineal en A) fallan claramente; ni la dependencia en x ni la de z coinciden en forma ni constantes. Prediccion: cada modelo en su terreno; sd por bootstrap mas 3% por extrapolacion."}
json.dump(out,open("resp.json","w"),indent=1)
for k in list(y)[:3]+list(y)[20:23]: print(k,y[k],s[k])
