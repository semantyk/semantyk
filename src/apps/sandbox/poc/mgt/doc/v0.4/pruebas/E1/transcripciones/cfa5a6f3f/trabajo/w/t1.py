import numpy as np,pandas as pd,time,scipy.stats as st
from lat import *
s=0.21;k=1/s**2
for dx in (0.01,0.005,0.0025):
    pu=pmf_from_pdf(st.gamma(k,scale=1/k).pdf,dx,3)
    c=0.06
    pv=pmf_from_pdf(lambda x:0.8*st.norm(0.75,0.75*c).pdf(x)+0.2*st.norm(2,2*c).pdf(x),dx,4)
    t=time.time()
    print(dx,[ (round(wait_mean(r,pu,pv,dx)[0],5)) for r in (0.3,0.5,0.8,0.9,0.95)],time.time()-t)
