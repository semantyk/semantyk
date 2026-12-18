import pickle,numpy as np,pandas as pd,networkx as nx
exec(open('post.py').read().split("# E2only")[0])
X=pickle.load(open('Xcf.pkl','rb'))
s0,s1=cv(X['rand2'],X['neither']);
r=rankdata(np.r_[s0,s1]) if 'rankdata' in dir() else None
from scipy.stats import rankdata
r=rankdata(np.r_[s0,s1]);print('auc rand2 vs neither',(r[len(s0):].sum()-len(s1)*(len(s1)+1)/2)/(len(s0)*len(s1)))
# extra feats: CN via E2only-edge graph S, and via E1 graph, edges at node in S
def load(f):
    d=pd.read_csv(f); return [frozenset(x) for x in zip(d.u,d.v)]
E1=set(load('vista_1.csv'));E2=set(load('vista_2.csv'))
S=nx.Graph();S.add_edges_from(map(tuple,E2-E1));G1=nx.Graph();G1.add_edges_from(map(tuple,E1))
def ex(e):
    u,v=tuple(e)
    nu=set(S[u]) if u in S else set();nv=set(S[v]) if v in S else set()
    n1u=set(G1[u]) if u in G1 else set();n1v=set(G1[v]) if v in G1 else set()
    nu.discard(v);nv.discard(u);n1u.discard(v);n1v.discard(u)
    return [np.log1p(len(nu&nv)),np.log1p(len(nu&n1v)+len(nv&n1u)),np.log1p(len(nu)+len(nv)),np.log1p(len(n1u)+len(n1v)), (len(nu)+1)/(len(n1u)+1)+(len(nv)+1)/(len(n1v)+1)]
X2={k:np.hstack([X[k],np.array([ex(e) for e in groups[k]])]) for k in ['both','E1only','E2only']}
T2=np.vstack([X2['both'],X2['E1only']])
for lam in [0.3,1,3]:
  for nm,(A,B) in {'base':(T,X['E2only']),'ext':(T2,X2['E2only'])}.items():
    a,b=cv(A,B,lam=lam);r=rankdata(np.r_[a,b]);print(lam,nm,'auc',round((r[len(a):].sum()-len(b)*(len(b)+1)/2)/(len(a)*len(b)),4),'pi',np.round(piest(a,b),3))
pickle.dump(X2,open('X2.pkl','wb'))
