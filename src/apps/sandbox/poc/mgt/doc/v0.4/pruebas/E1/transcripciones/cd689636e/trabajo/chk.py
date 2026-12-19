import pickle,numpy as np
th=[];sites=None
for f in ['samp_11_1_0.pkl','samp_12_1_0.pkl','samp_13_1_1.pkl','samp_14_1_1.pkl']:
    d=pickle.load(open(f,'rb')); sites=d['sites']; th+=[s['theta'] for s in d['samples']]
th=np.array(th)
dy=th[:,:,12:].mean(2)-th[:,:,:12].mean(2)
lvl=th.mean(2).mean(0)
for s,m,sd,l in zip(sites,dy.mean(0),dy.std(0),lvl): print(s,round(m,3),round(sd,3),round(np.exp(l)*1000,2))
# seasonal shape: mean theta by calendar month minus site mean
sea=(th.mean(0)-th.mean(0).mean(1,keepdims=True))
hi=lvl>np.log(0.008)
print(np.round(sea[hi].reshape(-1,2,12).mean((0,1)),3))
