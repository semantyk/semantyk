exec(open('/tmp/e2/r49237f0a/b.py').read().split("for log in")[0])
def feats(X,m):
    R=X.frac_rural.values; L=np.log(X.ingreso_mediano.values); E=np.log(X.er.values)
    I=X.ingreso_mediano.values
    cols={1:[R,L],4:[R,I],5:[R,L,E],6:[R,I,E],7:[R,E],8:[R,L,E,R**2]}[m]
    return np.c_[np.ones(len(R)),*cols]
for m in [1,4,5,6,7,8]:
  for tau in [0.05,0.1]:
    errs=[]
    for k in O.k.unique():
        tr=O[O.k!=k]; b=fit(tr,m,True,tau)
        te=O[O.k==k]; mu=pred(b,[k],m,True)[0]
        y=te.v.mean(); errs.append(abs(mu-y)/(r.e[k]+y))
    b=fit(O,m,True,tau)
    mu=pred(b,O.k.values,m); rz=(O.v-mu)/mu
    print(m,tau,np.round(np.mean(errs)*100,3),np.round(np.max(errs)*100,2),np.round(b,3),'resid sd',np.round(rz.std(),3))
