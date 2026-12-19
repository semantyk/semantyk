import json,sys,time
d=json.load(open('/tmp/e1/cb2b6782a/instancia.json'))
n=d['universo'];S=[set(s) for s in d['subconjuntos']]
print(len(S), 'dups', len(S)-len({tuple(sorted(s)) for s in S}))
cov={e:[i for i,s in enumerate(S) if e in s] for e in range(n)}
print('min cover count',min(len(v) for v in cov.values()))
sols=[];nodes=[0]
def search(rem,avail,chosen):
    nodes[0]+=1
    if not rem: sols.append(list(chosen)); return len(sols)>=2
    e=min(rem,key=lambda e:sum(1 for i in cov[e] if i in avail))
    for i in [i for i in cov[e] if i in avail]:
        s=S[i]
        nav={j for j in avail if not (S[j]&s)}
        chosen.append(i)
        if search(rem-s,nav,chosen): return True
        chosen.pop()
    return False
t=time.time();search(set(range(n)),set(range(len(S))),[])
print('sols',sols,'nodes',nodes[0],time.time()-t)
if sols: json.dump(sorted(sols[0]),open('/tmp/e1/cb2b6782a/w/sol.json','w'))
