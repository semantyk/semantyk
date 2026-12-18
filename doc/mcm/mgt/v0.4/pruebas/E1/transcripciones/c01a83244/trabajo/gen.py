n=2000
ev=list(range(2,n+1,2)); od=list(range(1,n+1,2))
r=n%6
if r==2:
    od[0],od[1]=od[1],od[0]; od.remove(5); od.append(5)
elif r==3:
    ev.remove(2); ev.append(2); od.remove(1); od.remove(3); od+= [1,3]
cols=[c-1 for c in ev+od]
assert sorted(cols)==list(range(n))
assert len(set(i+c for i,c in enumerate(cols)))==n and len(set(i-c for i,c in enumerate(cols)))==n
open('sol.txt','w').write(' '.join(map(str,cols)))
print('ok')
