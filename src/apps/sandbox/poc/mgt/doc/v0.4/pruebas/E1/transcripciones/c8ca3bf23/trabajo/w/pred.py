exec(open('fit.py').read().split("th0=")[0])
th=np.load('th.npy'); a,lam,A,x0=th
z=pd.read_csv('/tmp/e1/c8ca3bf23/zona_x.csv')
z['y']=I(z.x.values,z.p.values,a,lam,A,0.0)
z.to_csv('/tmp/e1/c8ca3bf23/w/resp.csv',index=False)
print(z.shape, np.isfinite(z.y).all()); print(z.groupby('p').y.agg(['max','min']))
