exec(open('fit.py').read().split("th0=")[0])
lo=groups[:4]; hi=groups[4:]
for name,tr,te in [('lo->hi',lo,hi),('hi->lo',hi,lo)]:
    s=least_squares(lambda t:res(t,tr),[0.6,6.64e-4,1.0,0.0],x_scale=[0.01,1e-5,0.01,0.01])
    print(name,s.x,[round((res(s.x,[g])**2).mean(),3) for g in te])
# power-law p mapping: z = p^g
def res2(th,gs=groups):
    a,lam,A,x0,g=th
    r=[]
    for p,x,y in gs:
        m=I(x,p**g*1000**(1-g),a,lam,A,x0); sig=0.01*np.abs(m)+0.003*m.max(); r.append((m-y)/sig)
    return np.concatenate(r)
s=least_squares(res2,[0.6,6.79e-4,1,0,1],x_scale=[0.01,1e-5,0.01,0.01,0.01]); print('gamma',s.x,(s.fun**2).sum())
