import time,numpy as np
from model import *
th=(20.5,0.8195,0.7639,278)
for h in [0.01,0.004]:
    t=time.time()
    print(h,[round(y(th,r,h),6) for r in [0.9,0.92,0.94,0.95]],time.time()-t,flush=True)
t=time.time()
zx=[0.3,0.35,0.4,0.45,0.5,0.55,0.6,0.65,0.7,0.75,0.8]
print([f'{y(th,r,0.004):.5g}' for r in zx],time.time()-t)
print([f'{y(th,r,0.002):.5g}' for r in zx[:3]])
print(ylow(th,0.15), ylow(th,0.3), ylow(th,0.11))
