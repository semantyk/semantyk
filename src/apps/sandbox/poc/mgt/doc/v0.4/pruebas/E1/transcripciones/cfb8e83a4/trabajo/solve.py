import json
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
d=json.load(open('instancia.json'))
print(d.keys() if isinstance(d,dict) else type(d))
U=d.get('universo') or d.get('universe'); S=d.get('subconjuntos') or d.get('subsets')
if isinstance(U,int): U=list(range(U))
n=len(S); print(len(U),n)
cl=[]; top=n
for e in U:
    lits=[i+1 for i in range(n) if e in S[i]]
    enc=CardEnc.equals(lits=lits,bound=1,top_id=top,encoding=EncType.pairwise if len(lits)<30 else EncType.seqcounter)
    top=max(top,enc.nv); cl+=enc.clauses
s=Cadical153(bootstrap_with=cl)
print(s.solve())
m=s.get_model(); sol=[i for i in range(n) if m[i]>0]
cnt={}
for i in sol:
    for e in S[i]: cnt[e]=cnt.get(e,0)+1
assert all(cnt.get(e,0)==1 for e in U) and len(cnt)==len(U)
print(sol); json.dump(sol,open('resp.json','w'))
# uniqueness
s.add_clause([-(i+1) for i in sol]); print('otra:',s.solve())
