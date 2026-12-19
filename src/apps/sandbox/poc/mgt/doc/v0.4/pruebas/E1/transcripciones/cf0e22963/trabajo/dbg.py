import os,sys
os.environ['MI']='0'
src=open('model2.py').read().split("ck='ck2")[0]
exec(src)
import numpy as np
p=np.load('ck2_0.3_0.25.npy')
print(nll(p))
q=p.copy(); q[2*S:3*S]=-0.018; q[3*S:4*S]=-0.266; q[4*S]=-0.018; q[4*S+1]=-0.266
print(nll(q))
mu,a,b,g=unpack(p); print(np.round(a,2)); print(np.round(b,2))
