import pandas as pd, numpy as np
A=pd.read_csv('registro_A.csv'); B=pd.read_csv('registro_B.csv')
a=A.lectura_A.values; ta=A.tipo.values; b=B.hora_B.values; tb=B.tipo.values
# chunks of B, find offset d = a - b peak
for lo in range(0,172800,10000):
    mb=(b>=lo)&(b<lo+10000)
    if mb.sum()<10: print(lo,'few'); continue
    diffs=[]
    for bi,ti in zip(b[mb],tb[mb]):
        m=(ta==ti)&(np.abs(a-bi+1900)<200)
        diffs.extend(a[m]-bi)
    diffs=np.array(diffs)
    h,e=np.histogram(diffs,bins=np.arange(-2100,-1700,0.5))
    k=h.argmax(); print(lo,mb.sum(),e[k],h[k],np.sort(h)[-3:])
