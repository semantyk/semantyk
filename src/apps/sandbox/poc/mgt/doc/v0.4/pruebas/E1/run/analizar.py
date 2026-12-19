"""Efecto pareado por brazo, por problema y total, desde corridas.jsonl. Uso: python3 analizar.py [ruta a corridas.jsonl]"""
import json,sys,random,collections,os
p=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(__file__),"..","corridas.jsonl")
R=[json.loads(l) for l in open(p)]
def efecto(fase,a,b,B=20000,seed=1):
    q={(r["problema"],r["replica"],r["brazo"]):r["q"] for r in R if r["fase"]==fase}
    por=collections.defaultdict(list)
    for (pr,rep,br),v in q.items():
        if br==a and (pr,rep,b) in q: por[pr].append(v-q[(pr,rep,b)])
    probs=sorted(por); celdas=[d for pr in probs for d in por[pr]]
    m=sum(celdas)/len(celdas); rnd=random.Random(seed); bs=[]
    for _ in range(B):
        s=[d for pr in (rnd.choice(probs) for _ in probs) for d in por[pr]]; bs.append(sum(s)/len(s))
    bs.sort(); return m,bs[int(.025*B)],bs[int(.975*B)],len(celdas),{pr:sum(v)/len(v) for pr,v in por.items()}
for fase,pares in (("piloto",[("mgt","control"),("mgt","placebo"),("placebo","control")]),
                   ("principal",[("mgt","control"),("mgt","placebo"),("placebo","control")]),
                   ("sondeo",[("mgt","control"),("mgt_adenda","mgt"),("mgt_adenda","control")])):
    for a,b in pares:
        m,lo,hi,n,pp=efecto(fase,a,b)
        print(f"{fase:9s} {a}-{b}: {m:+.4f} IC95 [{lo:+.4f}, {hi:+.4f}] n={n}  "+" ".join(f"{k}:{v:+.3f}" for k,v in sorted(pp.items())))
