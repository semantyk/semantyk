import numpy as np, pickle, sys
P=pickle.load(open('pairs.pkl','rb')); r=np.load(sys.argv[1])
v2o=P['v2o']; v1o=P['v1o']
o=np.argsort(-r); cs=np.cumsum(r[o]); tot=r.sum()+len(v1o)
best=(0,0)
for k in range(len(r)+1):
    tp=(cs[k-1] if k else 0)+len(v1o); f=2*tp/(k+len(v1o)+tot)
    if f>best[0]: best=(f,k)
print('expected F1',best, 'thr',r[o[best[1]-1]])
sel=[v2o[i] for i in o[:best[1]]]+list(v1o)
with open(sys.argv[2],'w') as fh:
    fh.write('u,v\n')
    for e in sel: a,b=sorted(e); fh.write(f'{a},{b}\n')
print(len(sel))
