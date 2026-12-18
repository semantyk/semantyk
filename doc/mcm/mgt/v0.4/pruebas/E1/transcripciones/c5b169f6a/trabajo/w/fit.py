import sys
exec(open('w/hmm.py').read())
mu0=[]
for i in range(S):
    v=np.r_[Aobs[i][~np.isnan(Aobs[i])], (Bobs[i,:12]-0.93)[~np.isnan(Bobs[i,:12])],(Bobs[i,12:]+0.54)[~np.isnan(Bobs[i,12:])]]
    mu0.append(np.mean(v) if len(v) else np.log(0.002))
base=[0.93,-0.54,np.log(.08),np.log(.08),np.arctanh(.6),np.log(.4)]
if SEAS=='sin': th0=np.r_[base,-0.2,-0.1,np.log(.08),mu0]
elif SEAS=='none': th0=np.r_[base,np.log(.08),mu0]
else: th0=np.r_[base,np.zeros(11),np.log(.08),mu0]
import time; t0=time.time(); print(nll(th0),time.time()-t0)
r=minimize(nll,th0,method='L-BFGS-B',options={'maxiter':500})
print(r.fun,r.message,r.nit); d=unpack(r.x)
print({k:(round(float(v),4) if np.ndim(v)==0 else np.round(v,3).tolist()) for k,v in d.items() if k!='mu'})
np.save(f'w/th_{SEAS}.npy',r.x)
