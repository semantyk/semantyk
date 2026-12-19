import sys
def construct(n):
    evens=list(range(2,n+1,2)); odds=list(range(1,n+1,2))
    r=n%6
    if r==2:
        odds=[3,1]+[x for x in odds if x not in (1,3,5)]+[5]
    elif r==3:
        evens=evens[1:]+[2]; odds=[x for x in odds if x not in (1,3)]+[1,3]
    return [x-1 for x in evens+odds]
def attacks(c):
    n=len(c); from collections import Counter
    t=0
    for key in (lambda i:c[i], lambda i:i+c[i], lambda i:i-c[i]):
        cnt=Counter(key(i) for i in range(n))
        t+=sum(v*(v-1)//2 for v in cnt.values())
    return t
def brute(c):
    n=len(c);return sum(1 for i in range(n) for j in range(i+1,n) if c[i]==c[j] or abs(c[i]-c[j])==j-i)
for n in range(4,60):
    c=construct(n); assert sorted(c)==list(range(n)); assert brute(c)==0,n
n=2000;c=construct(n);print(attacks(c),brute(c),sorted(c)==list(range(n)))
open('../resp.txt','w').write('\n'.join(map(str,c))+'\n')
