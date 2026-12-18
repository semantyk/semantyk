import numpy as np
p=np.load('w/p_q11mp.npy'); K=p[0]; tz=np.exp(p[1]); zz=p[2]; tp=np.exp(p[3]); zp=p[4]
# denominator 1+2 zp tp s + tp^2 s^2 roots
r=np.roots([tp**2,2*zp*tp,1]); print('poles',r, 'taus',-1/r)
rz=np.roots([tz**2,2*zz*tz,1]); print('zeros',rz)
c=K*tz**2/tp**2
num=lambda s: K*(1+2*zz*tz*s+tz**2*s**2); den=lambda s: (1+2*zp*tp*s+tp**2*s**2)
for pr in r:
    t=-1/pr; other=[q for q in r if q!=pr][0]
    # residue form a/(1+s t): a = num(pr)/ (tp^2 (pr-other)) * (-1/t)... compute numerically
    a=(num(pr)/(tp**2*(pr-other)))*(1/(-pr))*(-1)
    print('tau',t,'rate',1/t)
s=1j*np.logspace(-2,5,7)
# solve a1,a2 by linear lsq
taus=-1/r
A=np.c_[1/(1+s*taus[0]),1/(1+s*taus[1])]
f=num(s)/den(s)-c
print('c',c,'a',np.linalg.lstsq(A,f,rcond=None)[0])
