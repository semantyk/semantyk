import pandas as pd, numpy as np
pa,pb=np.load('pairs.npy'); d=pa-pb
c0,c1=-1.90774220e+03,-7.63510873e-05
res=d-(c0+c1*pb)
for lo in range(0,180000,10000):
    m=(pb>=lo)&(pb<lo+10000)
    if m.sum(): print(lo,m.sum(),np.median(res[m])*1000, (res[m]>0.02).mean())
pos=res[res>0.02]; print(len(pos),np.percentile(pos,[10,50,90,99]))
A=pd.read_csv('registro_A.csv'); Z=pd.read_csv('zona_x.csv')
a=A.lectura_A.values
t=(a-c0)/(1+c1)
print(np.histogram(t,bins=np.arange(0,180001,5000))[0])
tz=(Z.lectura_A.values-c0)/(1+c1); print(np.sort(tz).round(1))
# A density near gap
print(np.histogram(t,bins=np.arange(115000,140001,2500))[0])
