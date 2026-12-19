import sys
x=[int(v) for v in open(sys.argv[1]).read().split()]
L=len(x); best=L
for d in range(1,L+1):
    s=0
    for k in range(d,L+1,d):
        s+=x[k-1]
        if abs(s)>2: best=min(best,k-1); break
print(len(x),best)
