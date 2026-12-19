import numpy as np, pandas as pd
from scipy.optimize import least_squares
lo=pd.read_csv('regimen_bajo.csv'); hi=pd.read_csv('regimen_alto.csv')
d=pd.concat([lo,hi]); X=d.x.values; Y=d.y.values; lx=np.log(X); ly=np.log(Y)
z=pd.read_csv('zona_x.csv').x.values
def gen(t,x):
    lA,a,lB,b,lp=t; p=np.exp(lp); lx=np.log(x)
    u=p*(lA-a*lx); v=p*(lB-b*lx)
    return np.logaddexp(u,v)/p
def add(t,x):
    lA,a,lB,b=t; lx=np.log(x); return np.logaddexp(lA-a*lx,lB-b*lx)
r=least_squares(lambda t:add(t,X)-ly,[2,1.7,2.8,0.7])
print('add',r.x,np.std(r.fun),r.cost)
best=None
for p0 in [0.3,0.5,1,2,3,5]:
    r2=least_squares(lambda t:gen(t,X)-ly,[2,1.7,2.8,0.7,np.log(p0)])
    print('gen',p0,r2.x,np.exp(r2.x[4]),np.std(r2.fun),r2.cost)
    if best is None or r2.cost<best.cost: best=r2
print('resid lo',np.std(best.fun[:len(lo)]),'hi',np.std(best.fun[len(lo):]))
print(np.exp(add(r.x,z)))
print(np.exp(gen(best.x,z)))
res=best.fun
s=np.sign(res); print('runs',1+np.sum(s[1:]!=s[:-1]),'n',len(s))
# alternative: log-space tanh blend of slopes: dlny/dlnx = -b - (a-b)/(1+ (x/x0)^c)  -> integrate
from scipy.special import expit
def alt(t,x):
    C,a,b,l0,c=t; u=np.log(x)-l0
    # slope s(u)= -b-(a-b)*sigmoid(-c u); integral of sigmoid(-c u) du = -log(1+exp(-c u))/c ... 
    return C - b*u - (a-b)*(-np.logaddexp(0,-c*u)/c)
r3=least_squares(lambda t:alt(t,X)-ly,[0,1.75,0.68,-1,1])
print('alt',r3.x,np.std(r3.fun))
# erf blend
from scipy.special import erf
from scipy.integrate import cumulative_trapezoid
def alt2(t,x):
    C,a,b,l0,w=t; u=np.log(x)-l0
    g=np.linspace(-20,20,8001); sl=-b-(a-b)*0.5*(1-erf(g/w)); I=cumulative_trapezoid(sl,g,initial=0); I-=np.interp(0,g,I)
    return C+np.interp(u,g,I)
r4=least_squares(lambda t:alt2(t,X)-ly,[0,1.75,0.68,-1,1])
print('erf',r4.x,np.std(r4.fun))
print(np.exp(alt2(r4.x,z)))
# bootstrap gen
rng=np.random.default_rng(0); P=[]
for i in range(300):
    yb=gen(best.x,X)+rng.normal(0,0.005,len(X))
    rb=least_squares(lambda t:gen(t,X)-yb,best.x); P.append(np.exp(gen(rb.x,z)))
P=np.array(P); print('rel sd',P.std(0)/P.mean(0))
pd.DataFrame({'x':pd.read_csv('zona_x.csv').x,'y':np.exp(gen(best.x,z))}).to_csv('resp.csv',index=False)
