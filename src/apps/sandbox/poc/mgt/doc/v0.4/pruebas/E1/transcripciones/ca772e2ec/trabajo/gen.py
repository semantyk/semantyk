n=2000
ev=list(range(2,n+1,2))
od=list(range(1,n+1,2))
if n%6==2:
    od=[3,1]+[x for x in od if x not in (1,3,5)]+[5]
p=[x-1 for x in ev+od]
assert sorted(p)==list(range(n))
from collections import Counter
d1=Counter(i+c for i,c in enumerate(p)); d2=Counter(i-c for i,c in enumerate(p))
conf=sum(v*(v-1)//2 for v in d1.values())+sum(v*(v-1)//2 for v in d2.values())
print("conflicts",conf)
open('resp.txt','w').write("\n".join(map(str,p))+"\n")
