exec(open('joint.py').read().split('for n in')[0])
isB=np.r_[np.zeros(13),np.ones(17)]
for n in [2,3,4]:
  for lk in [-0.3,-0.2,-0.1,0,0.1,0.2,0.3]:
    def res(p): return np.log(y)-f(p,L,n)-lk*isB
    best=None
    for llc in np.linspace(2,7,11):
        s=least_squares(res,[0.94,1.7,1.0,llc])
        if best is None or s.cost<best.cost: best=s
    s=best
    print(n,'k=%.2f'%np.exp(lk),np.round(s.x,3),'chi2=%.1f A%.1f'%(np.sum((s.fun/.005)**2),np.sum((s.fun[:13]/.005)**2)))
