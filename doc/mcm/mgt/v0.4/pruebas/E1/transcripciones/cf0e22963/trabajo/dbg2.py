import os,sys
src=open('model2.py').read().split("ck='ck2")[0]
exec(src)
p=np.load('ck2_0.3_0.25.npy')
g=grad(p)
# check vs full FD for a few coords
for j in [5, 2*S+3, 3*S+3, 4*S, 4*S+1, 4*S+4]:
    h=1e-5; pp=p.copy(); pp[j]+=h; pm=p.copy(); pm[j]-=h
    print(j, g[j], (nll(pp)-nll(pm))/(2*h))
