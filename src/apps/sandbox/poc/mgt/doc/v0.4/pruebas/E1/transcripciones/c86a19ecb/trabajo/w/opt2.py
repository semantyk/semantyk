import numpy as np, sys, time
exec(open('opt.py').read().split('rng=')[0])
rng=np.random.default_rng(int(sys.argv[1]))
patterns=[[6]*5,[5]*6,[6,5,6,5,6,2],[5,6,5,6,5,3],[6,5,6,5,4,4],[5,5,5,5,5,5],[6,6,6,6,6],[6,5,6,6,5,2],[5,4,5,4,5,4,3],[6,6,6,6,5,1],[5,6,6,6,6,1]]
best=0;t=time.time();k=0
while time.time()-t<160:
    pat=patterns[k%len(patterns)];k+=1
    if rng.random()<0.5: pat=pat[::-1]
    P=[]
    R=len(pat)
    for i,c in enumerate(pat):
        y=(i+0.5)/R
        off=(0.5/c if i%2 else 0.0)*rng.random()
        for j in range(c):
            P.append([((j+0.5)/c+off*0.3)%1,y])
    P=np.array(P)
    if rng.random()<0.5: P=P[:,::-1]
    P=np.clip(P+rng.normal(0,rng.choice([0.01,0.03,0.06]),P.shape),0.02,0.98)
    P=polish(P);P=polish(P)
    s=score(P)
    if s>best+1e-12:
        best=s;bestP=P;print(best,pat,flush=True)
np.savetxt(f'b2_{sys.argv[1]}.txt',bestP,fmt='%.15f')
print('final',best,k)
