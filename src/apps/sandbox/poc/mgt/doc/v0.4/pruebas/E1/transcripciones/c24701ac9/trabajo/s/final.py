import sys; sys.path.insert(0,'s')
from jac import *
if __name__=='__main__':
    ths=[(20.63,0.76325,2.0768,0.0593),(20.0,0.76325,2.0768,0.0593)]
    with Pool(2) as pl: res=pl.map(run,ths)
    med=np.load('s/med_0.006.npy')
    for r in res:
        print(r[0],'hi ratio',np.round(np.array(r[1])/[1.2484,1.616,2.2719,2.7695],4),'lo',r[3])
        print(' mids',np.round(r[2],6),' vs linear med',np.round(np.log((np.array(r[2])+.001)/(med+.001)),4))
    import pickle; pickle.dump(res,open('s/final.pkl','wb'))
