import numpy as np, sys
sys.path.insert(0,'.')
from model import *
base=dict(p=0.1805,mu1=-0.27105,s1=0.0588,s2=0.0604)
for k in [19,20,21,21.18,22,23,25]:
    print(k,[low(r,k,**base) for r in (0.11,0.15)])
