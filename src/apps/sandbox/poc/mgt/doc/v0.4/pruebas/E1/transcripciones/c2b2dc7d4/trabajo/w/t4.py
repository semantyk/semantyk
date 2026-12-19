from core import *
t=(21.18,0.76390,2.07184,0.05886,0.06044)
for r in [0.08,0.11,0.15,0.2,0.3]: print(r,low(t,r))
import time
for h in [0.008,0.004]:
  s=time.time(); print(h,ywait(t,0.95,h=h),ywait(t,0.3,h=h),ywait(t,0.15,h=h),time.time()-s)
