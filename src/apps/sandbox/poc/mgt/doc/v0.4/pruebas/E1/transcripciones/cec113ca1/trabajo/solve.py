import json
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
d=json.load(open('instancia.json'))
S=d['subconjuntos'];U=d['universo']
cov=[[] for _ in range(U)]
for i,s in enumerate(S):
    for e in s: cov[e].append(i+1)
top=len(S);cl=[]
for e in range(U):
    enc=CardEnc.equals(lits=cov[e],bound=1,top_id=top,encoding=EncType.pairwise if len(cov[e])<40 else EncType.seqcounter)
    top=max(top,enc.nv);cl+=enc.clauses
sol=Cadical153(bootstrap_with=cl)
print(sol.solve())
m=sol.get_model()
ch=[i for i in range(len(S)) if m[i]>0]
c=[0]*U
for i in ch:
    for e in S[i]: c[e]+=1
print(ch, all(x==1 for x in c))
json.dump(ch,open('resp.json','w'))
# check uniqueness
sol.add_clause([-(i+1) for i in ch]); print('otra:',sol.solve())
