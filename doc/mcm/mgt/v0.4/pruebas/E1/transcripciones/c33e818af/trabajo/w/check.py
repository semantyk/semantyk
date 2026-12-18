import sys
v=[int(t) for t in open(sys.argv[1]).read().split()]
L=len(v);best=L
for d in range(1,L+1):
    s=0
    for k in range(d,L+1,d):
        s+=v[k-1]
        if abs(s)>2: best=min(best,k-1);break
print('valid prefix',best,'of',L)
