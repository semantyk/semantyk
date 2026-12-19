import numpy as np, sys, pickle
sys.path.insert(0,'/tmp/e1/ca484b3e1')
from sq import *
from pmin import run
for f in sys.argv[1:]:
    out=pickle.load(open(f,'rb'))
    for i,(E,z) in enumerate(out[:6]):
        z2,(s,w,_)=run(z.copy(),4.68)
        print(f,i,"%.2e"%E,"%.6f"%s,w,flush=True)
        pickle.dump(z2,open(f.replace('.pkl','_p%d.pkl'%i),'wb'))
