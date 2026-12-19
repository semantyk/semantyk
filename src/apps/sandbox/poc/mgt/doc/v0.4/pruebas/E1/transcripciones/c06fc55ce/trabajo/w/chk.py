import sys,itertools
P=[tuple(map(int,l.split())) for l in open(sys.argv[1]) if l.strip()]
assert len(set(P))==len(P) and all(0<=a<24 and 0<=b<24 for a,b in P)
bad=0
for a,b,c in itertools.combinations(P,3):
    if (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])==0: bad+=1
print(len(P),'bad',bad)
