import sys; sys.path.insert(0,'s')
from solver import *
def W(Ud,comps,rho,h=0.01):
    L=int((6+12/(1-rho))/h); return mean_wait(Ud,comps,rho,h,L=L,tol=1e-10)[0]
def allpred(Ud,comps,rhos_hi=(0.9,0.92,0.94,0.95),rhos_lo=(0.05,0.08,0.11,0.15),mid=()):
    hi=[W(Ud,comps,r) for r in rhos_hi]; lo=[low_y(Ud,comps,r) for r in rhos_lo]
    md=[W(Ud,comps,r,0.005) for r in mid]
    return hi,lo,md
