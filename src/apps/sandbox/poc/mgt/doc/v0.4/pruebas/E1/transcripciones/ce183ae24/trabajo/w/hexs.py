import numpy as np, sys, time
sys.argv=[sys.argv[0],'0','0']+sys.argv[1:]
exec(open('opt.py').read().split('seed=int')[0])
import itertools
rng=np.random.default_rng(int(sys.argv[3]))
best=0;t=time.time();cnt=0
# hex row configs: rows with counts summing to 30
configs=[]
for nr in range(4,8):
    for counts in itertools.product(range(3,9),repeat=nr):
        if sum(counts)==30 and max(counts)-min(counts)<=1: configs.append(counts)
print(configs)
while time.time()-t<float(sys.argv[4]):
    c=configs[rng.integers(len(configs))]
    pts=[]
    nr=len(c)
    for i,k in enumerate(c):
        y=(i+0.5)/nr
        off=rng.random()*0.5
        for j in range(k):
            pts.append(((j+0.5+ (0.25 if i%2 else -0.25)*rng.random())/k,y))
    P0=np.clip(np.array(pts)+rng.normal(0,0.02,(N,2)),0.01,0.99)
    if rng.random()<0.5: P0=P0[:,::-1].copy()
    P,s=solve(P0);cnt+=1
    if s>best+1e-12:
        best=s;print(best,c,flush=True);np.savetxt(f'hbest_{sys.argv[3]}.txt',P,fmt='%.15f')
print('cnt',cnt)
