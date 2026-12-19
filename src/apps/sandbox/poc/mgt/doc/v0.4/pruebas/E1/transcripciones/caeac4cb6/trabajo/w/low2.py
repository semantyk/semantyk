import numpy as np
exec(open('low.py').read().split('for vk in')[0])
for (p,a,b,cv) in [(0.2,0.75,2.0,0.06),(0.18,0.764,2.074,0.06),(0.2,0.7446,2.021,0.06),(0.2,0.75,2.0,0.08)]:
  for shape in [15,20,25,30]:
    Ud=stats.gamma(shape,scale=1/shape)
    out=[]
    for rho in [0.11,0.15,0.3]:
        y,pw=ylow(Ud,Vcomps('ln',cv,p,a,b),rho); out.append(f'{rho}: y={y:.3g} N={pw*1e7:.3g}')
    print(p,a,b,cv,shape,' | '.join(out))
