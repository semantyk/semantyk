import random,os,sys; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
from disc import prefijo_valido
best=0
for seed in range(20):
    random.seed(seed); n=1; s={}
    x=[]
    while True:
        divs=[d for d in range(1,n+1) if n%d==0]
        opts=[v for v in (1,-1) if all(abs(s.get(d,0)+v)<=2 for d in divs)]
        if not opts: break
        # codicioso: minimizar suma de |s|
        opts.sort(key=lambda v:(sum(abs(s.get(d,0)+v) for d in divs),random.random()))
        v=opts[0]; x.append(v)
        for d in divs: s[d]=s.get(d,0)+v
        n+=1
    best=max(best,len(x))
print(best); open(os.path.join(D,"L0.txt"),"w").write(str(best))
