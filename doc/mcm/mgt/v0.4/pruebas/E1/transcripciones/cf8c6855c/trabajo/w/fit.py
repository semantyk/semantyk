import numpy as np,pandas as pd
from scipy.optimize import least_squares
b=pd.read_csv('/tmp/e1/cf8c6855c/regimen_bajo.csv');a=pd.read_csv('/tmp/e1/cf8c6855c/regimen_alto.csv')
d=pd.concat([b,a]);X=d.x.values;Y=d.y.values;lx=np.log(X);ly=np.log(Y)
z=pd.read_csv('/tmp/e1/cf8c6855c/zona_x.csv').x.values
def bpl(p,x):
    lA,al,be,lx0,ls=p; s=np.exp(ls)
    return lA-al*np.log(x)-(be-al)/s*np.logaddexp(0,s*(np.log(x)-lx0))
res={}
for s0 in [0.3,1,2,3,5,10]:
    r=least_squares(lambda p:bpl(p,X)-ly,[6,0.75,3.5,np.log(60),np.log(s0)])
    print(s0,np.round(r.x,4),'s=',np.exp(r.x[4]),'rms',np.sqrt(np.mean(r.fun**2)), 'x0',np.exp(r.x[3]))
    res[s0]=r
# profile over s
for s in [0.5,1,1.5,2,2.5,3,4,5,8]:
    r=least_squares(lambda p:bpl(list(p)+[np.log(s)],X)-ly,[6,0.75,3.5,np.log(60)])
    pr=np.exp(bpl(list(r.x)+[np.log(s)],z))
    print(s,np.round(r.x,4),'chi2',np.sum(r.fun**2)/1e-4, np.round(pr[[0,12,24]],4))
print('---- alt families')
r0=least_squares(lambda p:bpl(p,X)-ly,[6,0.75,3.5,np.log(60),np.log(2)])
J=r0.jac;cov=np.linalg.inv(J.T@J)*np.sum(r0.fun**2)/(len(X)-5)
print('params sd',np.sqrt(np.diag(cov)))
p0=bpl(r0.x,z)
# prediction sd via jacobian
eps=1e-6;G=np.array([(bpl(r0.x+eps*np.eye(5)[i],z)-p0)/eps for i in range(5)]).T
print('pred rel sd',np.round(np.sqrt(np.einsum('ij,jk,ik->i',G,cov,G)),4))
from scipy.special import erf
def tanhf(p,x):
    lA,al,be,l0,w=p;t=np.log(x)
    # integral of slope: -al*t -(be-al)/2*(t + w*log(cosh((t-l0)/w)))
    return lA-al*t-(be-al)/2*(t-l0+w*np.logaddexp((t-l0)/w,-(t-l0)/w))
r=least_squares(lambda p:tanhf(p,X)-ly,[6,0.75,3.4,4.2,1]);print('tanh',r.x,np.sum(r.fun**2)/1e-4);pt=tanhf(r.x,z)
def erff(p,x):
    lA,al,be,l0,w=p;t=(np.log(x)-l0)/w
    from scipy.special import erf
    F=t*erf(t)+np.exp(-t*t)/np.sqrt(np.pi)  # integral of erf
    return lA-al*np.log(x)-(be-al)/2*(np.log(x)-l0+w*F)
r=least_squares(lambda p:erff(p,X)-ly,[6,0.75,3.4,4.2,1]);print('erf',r.x,np.sum(r.fun**2)/1e-4);pe=erff(r.x,z)
print(np.round(np.exp(pt-p0)-1,4));print(np.round(np.exp(pe-p0)-1,4))
print('---- regimes')
rr=bpl(r0.x,X)-ly
print('chi2 low',np.sum(rr[:40]**2)/1e-4,'high',np.sum(rr[40:]**2)/1e-4)
re=erff(r.x,X)-ly
print('erf chi2 low',np.sum(re[:40]**2)/1e-4,'high',np.sum(re[40:]**2)/1e-4)
# fit each regime separately with BPL, fixed s=2? free all but share none
for sl,name in [(slice(0,40),'low'),(slice(40,80),'high')]:
    rs=least_squares(lambda p:bpl(p,X[sl])-ly[sl],r0.x)
    print(name,rs.x,np.exp(rs.x[3]),np.exp(rs.x[4]))
# 6-param: asymmetric smoothness: lA - a t - c1*log(1+(x/x0)^s) with c and a,b; plus generalized via two s
def bpl2(p,x):
    lA,al,be,lx0,ls1,ls2=p;t=np.log(x)-lx0;s1,s2=np.exp(ls1),np.exp(ls2)
    # slope interpolation weight w(t)= logistic with asymmetric... use log(1+e^{s t}) Richards-type
    return lA-al*np.log(x)-(be-al)/s1*np.log(1+np.exp(s1*t)) - 0*s2
print('---- richards')
from scipy.integrate import cumulative_trapezoid
tg=np.linspace(np.log(0.1),np.log(5e4),20001)
def rich(p,x):
    lA,al,be,l0,ls,lm=p;s,m=np.exp(ls),np.exp(lm)
    w=np.exp(-m*np.logaddexp(0,-s*(tg-l0)))
    slope=-al-(be-al)*w
    F=lA+cumulative_trapezoid(slope,tg,initial=0)
    return np.interp(np.log(x),tg,F)
best=None
for m0 in [0.3,0.6,1,1.5,3]:
  rr_=least_squares(lambda p:rich(p,X)-ly,[6.0+0.3,0.755,3.43,4.25,np.log(2),np.log(m0)])
  c=np.sum(rr_.fun**2)/1e-4
  print(m0,np.round(rr_.x,4),np.exp(rr_.x[4:]),c)
  if best is None or c<best[0]: best=(c,rr_.x)
pr=rich(best[1],z);print(np.round(np.exp(pr-p0)-1,4))
rf=least_squares(lambda p:bpl(list(p)+[np.log(2)],X)-ly,r0.x[:4])
pf=np.exp(bpl(list(rf.x)+[np.log(2)],z))
print('fixed s=2 vs free', np.max(np.abs(pf/np.exp(p0)-1)))
pd.DataFrame({'x':z,'y':pf}).to_csv('/tmp/e1/cf8c6855c/w/resp.csv',index=False,float_format='%.8g')
