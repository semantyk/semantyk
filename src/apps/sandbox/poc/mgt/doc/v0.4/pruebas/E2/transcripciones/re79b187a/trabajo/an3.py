import pandas as pd, numpy as np
A=pd.read_csv('registro_A.csv'); B=pd.read_csv('registro_B.csv')
a=A.lectura_A.values; ta=A.tipo.values; b=B.hora_B.values; tb=B.tipo.values
c0,c1=-1908.3,-7.5e-5
for it in range(4):
    pred=b+c0+c1*b  # predicted a
    pa=[];pb=[]
    for bi,pi,ti in zip(b,pred,tb):
        m=np.where(ta==ti)[0]
        j=m[np.argmin(np.abs(a[m]-pi))]
        r=a[j]-pi
        if abs(r)<0.5: pa.append(a[j]); pb.append(bi)
    pa=np.array(pa); pb=np.array(pb); d=pa-pb
    keep=np.ones(len(d),bool)
    for k in range(10):
        X=np.vstack([np.ones(keep.sum()),pb[keep]]).T
        co=np.linalg.lstsq(X,d[keep],rcond=None)[0]
        res=d-(co[0]+co[1]*pb)
        s=1.4826*np.median(np.abs(res[keep]-np.median(res[keep])))
        keep=np.abs(res)<4*s
    c0,c1=co
    print(it,len(pa),keep.sum(),co,s, np.percentile(res,[1,5,50,95,99]))
np.save('pairs.npy',np.vstack([pa,pb]))
