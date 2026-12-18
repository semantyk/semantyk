import numpy as np
exec(open('u.py').read().split("print('none union")[0])
notobs=np.array([frozenset((nodes[a],nodes[b])) not in obs for a,b in zip(U,V)])
tot=0
for lo,hi in [(2,2),(3,3),(4,4),(5,6),(7,99)]:
    mT=(cuT>=lo)&(cuT<=hi); mR=(cuR>=lo)&(cuR<=hi)&notobs; mc=mN&(cuC>=lo)&(cuC<=hi)
    a=iT[mT].mean(); b=iR[mR].mean(); o=iC[mc].mean(); t=(o-b)/(a-b)
    a2=(c11T[mT]>0).mean(); b2=(c11R[mR]>0).mean(); o2=(c11C[mc]>0).mean(); t2=(o2-b2)/(a2-b2)
    tot+=t*mc.sum()
    print(lo,hi,'n',mc.sum(),'nR',mR.sum(),'intra T %.2f R %.2f none %.2f -> t %.2f'%(a,b,o,t),'| c11>0 T %.2f R %.2f none %.2f -> t %.2f'%(a2,b2,o2,t2))
print('est',tot)
# expected true missed by both with cU>=2
p1=0.586;p2=0.828
T=1330/p1; print('expected missed-both true with cU>=2', T*(1-p1)*(1-p2)*(cuT>=2).mean())
