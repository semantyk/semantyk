exec(open('fit.py').read().split("r=least_squares")[0])
def res2(q):
    return res([q[0],q[1],q[2],1.0,0.0])
r2=least_squares(res2,[1.2,np.log(6.7e-4),1])
print(r2.x,np.exp(r2.x[1]),np.mean(r2.fun**2))
# param covariance via jacobian
J=r2.jac; cov=np.linalg.inv(J.T@J); print('sd',np.sqrt(np.diag(cov)))
par1=np.load('par.npy'); par2=[*r2.x,1.0,0.0]
z=pd.read_csv('/tmp/e1/c995bf8e4/zona_x.csv')
y1=model(par1,z.p.values,z.x.values); y2=model(par2,z.p.values,z.x.values)
for p in np.unique(z.p):
    k=z.p.values==p
    print(p, np.linalg.norm(y1[k]-y2[k])/np.linalg.norm(y2[k]), y2[k].max())
# bootstrap-ish: sample params from cov
rng=np.random.default_rng(0); errs=[]
for i in range(200):
    q=rng.multivariate_normal(r2.x,cov); yy=model([*q,1,0],z.p.values,z.x.values)
    errs.append([np.linalg.norm(yy[z.p.values==p]-y2[z.p.values==p])/np.linalg.norm(y2[z.p.values==p]) for p in np.unique(z.p)])
print('param-uncertainty rel err',np.mean(errs,0))
# reference: box limit
box=np.where(np.abs(z.x.values)<par2[0]/2,par2[2],0.0)
print('box err',[np.linalg.norm(box[z.p.values==p]-y2[z.p.values==p])/np.linalg.norm(y2[z.p.values==p]) for p in np.unique(z.p)])
z['y']=y2; z.to_csv('/tmp/e1/c995bf8e4/w/sub.csv',index=False)
