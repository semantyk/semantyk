import sys,itertools
P=[tuple(map(int,l.split())) for l in open(sys.argv[1]) if l.strip()]
assert len(set(P))==len(P) and all(0<=a<24 and 0<=b<24 for a,b in P)
bad=0
for p,q,r in itertools.combinations(P,3):
    if (q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0])==0: bad+=1
print(len(P),'bad',bad)
