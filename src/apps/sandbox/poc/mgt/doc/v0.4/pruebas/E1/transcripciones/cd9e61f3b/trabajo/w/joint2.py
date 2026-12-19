exec(open('joint.py').read().split('for n in')[0])
def res1(p,n): return np.log(y)-f([p[0],p[1],1.0,p[2]],L,n)
for n in [1,1.25,1.5,1.75,2,2.5,3,4,6]:
    best=None
    for llc in np.linspace(2,7,11):
        s=least_squares(res1,[0.94,1.7,llc],args=(n,))
        if best is None or s.cost<best.cost: best=s
    s=best;chi=np.sum((s.fun/0.005)**2)
    p=[s.x[0],s.x[1],1.0,s.x[2]]
    print(n,np.round(s.x,3),'Lc=%.1f'%np.exp(s.x[2]),'chi2=%.1f'%chi,'chiA=%.1f chiB=%.1f'%(np.sum((s.fun[:13]/.005)**2),np.sum((s.fun[13:]/.005)**2)),np.round(np.exp(f(p,Z,n)),0))
