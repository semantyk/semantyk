import csv, random, json, sys, time
import numpy as np
D='/tmp/e2/rb924c2ea/'
T=[];
for r in csv.DictReader(open(D+'tareas.csv')):
    T.append(r)
n=len(T)
dur=[int(r['duracion']) for r in T]
req=[[int(r['r%d'%k]) for k in range(1,5)] for r in T]
pred=[[int(x) for x in r['predecesoras'].split(';')] if r['predecesoras'].strip() else [] for r in T]
cap=[int(r['capacidad']) for r in csv.DictReader(open(D+'recursos.csv'))]
succ=[[] for _ in range(n)]
for j in range(n):
    for i in pred[j]: succ[i].append(j)
H=sum(dur)+1
def sgs(order, P, S, d=dur):
    # serial SGS following order (must be precedence feasible wrt P)
    use=np.zeros((H,4),dtype=int)
    st=[None]*n
    for j in order:
        es=max([st[i]+d[i] for i in P[j]],default=0)
        t=es
        rj=np.array(req[j])
        while True:
            if d[j]==0: break
            blk=use[t:t+d[j]]+rj
            bad=np.where((blk>cap).any(axis=1))[0]
            if len(bad)==0: break
            t=int(t+bad[-1]+1)
        st[j]=t
        use[t:t+d[j]]+=rj
    return st
def ms(st): return max(st[j]+dur[j] for j in range(n))
def topo_from_prio(prio,P,S):
    indeg=[len(P[j]) for j in range(n)]
    avail=[j for j in range(n) if indeg[j]==0]
    out=[]
    while avail:
        j=min(avail,key=lambda x:prio[x]); avail.remove(j); out.append(j)
        for k in S[j]:
            indeg[k]-=1
            if indeg[k]==0: avail.append(k)
    return out
def fbi(st):
    # forward-backward improvement
    best=st; bm=ms(st)
    for _ in range(5):
        M=ms(best)
        # backward: schedule in reverse by decreasing finish
        fin=[best[j]+dur[j] for j in range(n)]
        order=sorted(range(n),key=lambda j:-fin[j])
        # reverse graph
        bst=sgs_rev(order)
        # bst are starts in reversed time; convert
        Mb=max(bst[j]+dur[j] for j in range(n))
        rs=[Mb-(bst[j]+dur[j]) for j in range(n)]
        order2=sorted(range(n),key=lambda j:rs[j])
        fst=sgs(order2,pred,succ)
        m=ms(fst)
        if m<bm: best,bm=fst,m
        else: break
    return best
def sgs_rev(order): return sgs(order,succ,pred)
