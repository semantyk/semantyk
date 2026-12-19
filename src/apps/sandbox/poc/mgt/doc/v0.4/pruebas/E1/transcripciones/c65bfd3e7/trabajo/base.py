import numpy as np
r2=np.sqrt(2); s=4+1/r2
L=[]
for i in range(3):
    for j in range(3-i):
        L.append((i+.5,j+.5,0)); L.append((s-i-.5,s-j-.5,0))
v=4/r2+.5
for k in range(5):
    u=-2*r2+k+.5
    L.append(((v+u)/r2,(v-u)/r2,np.pi/4))
np.savetxt('base.txt',np.array(L),fmt='%.15f')
