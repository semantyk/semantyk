import numpy as np
from opt2 import *
def build(k=4):
    s = k + 1/np.sqrt(2)
    X=[];Y=[];T=[]
    for i in range(k-1):
        for j in range(k-1-i):
            X.append(i+0.5);Y.append(j+0.5);T.append(0)
            X.append(s-i-0.5);Y.append(s-j-0.5);T.append(0)
    v = s/np.sqrt(2)
    for u in np.linspace(-2,2,5):
        X.append((u+v)/np.sqrt(2)); Y.append((v-u)/np.sqrt(2)); T.append(np.pi/4)
    return np.array(X+Y+T), s
if __name__=='__main__':
    z,s=build(); print(len(z)//3, s, energy(z,s)[0])
    np.save('start.npy', np.concatenate([z,[s]]))
