import sys
v=[0]+[int(t) for t in open(sys.argv[1]).read().split()]
L=len(v)-1
for p in [2,3,5,7,11,13]:
    agree=sum(1 for n in range(1,L//p+1) if v[p*n]==v[p]*v[n]); tot=L//p
    print(p, v[p], agree/tot)
for r in range(1,3):
    print('mod3 res',r, sum(v[n] for n in range(r,L+1,3)), sum(1 for n in range(r,L+1,3) if v[n]==(1 if r==1 else -1))/len(range(r,L+1,3)))
