import csv, math, json, sys
R=list(csv.DictReader(open('clientes.csv')));n=len(R)
X=[float(r['x']) for r in R];Y=[float(r['y']) for r in R]
S=[float(r['servicio']) for r in R];A=[float(r['abre']) for r in R];B=[float(r['cierra']) for r in R]
D=[[math.hypot(X[i]-X[j],Y[i]-Y[j]) for j in range(n)] for i in range(n)]
ref=json.load(open(sys.argv[1]))['ruta'];k=int(sys.argv[2]);m=len(ref)
# labels: dict (mask,lastidx)-> list of (d,t,route tuple)
L={(0,-1):[(0.0,0.0,())]}
for i in range(m):
    NL={}
    for (mask,li),labs in L.items():
        last=0 if li<0 else ref[li]
        for j in range(max(0,i-k+1),min(m,i+k)):
            if mask>>j&1: continue
            nm=mask|(1<<j)
            # all indices <= i-k+1 must be visited after placing position i
            lo=i-k+1
            if lo>=0 and (nm & ((1<<(lo+1))-1))!=(1<<(lo+1))-1: continue
            c=ref[j];dd=D[last][c]
            for d,t,rt in labs:
                ta=t+dd
                if ta>B[c]: continue
                nt=max(ta,A[c])+S[c];nd=d+dd
                key=(nm,j);lst=NL.setdefault(key,[])
                dom=False
                for (d2,t2,_) in lst:
                    if d2<=nd+1e-9 and t2<=nt+1e-9: dom=True;break
                if dom: continue
                lst[:]=[x for x in lst if not (nd<=x[0]+1e-9 and nt<=x[1]+1e-9)]
                lst.append((nd,nt,rt+(c,)))
    L=NL
best=None
for (mask,li),labs in L.items():
    for d,t,rt in labs:
        ft=t+D[ref[li]][0]
        if ft<=B[0]:
            v=d+D[ref[li]][0]
            if best is None or v<best[0]: best=(v,rt)
print(best[0])
json.dump({'ruta':list(best[1])},open(sys.argv[3],'w'))
