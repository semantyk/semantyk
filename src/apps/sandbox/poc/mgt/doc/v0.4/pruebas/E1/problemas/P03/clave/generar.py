import numpy as np, json, os, itertools
D=os.path.dirname(os.path.abspath(__file__)); r=np.random.default_rng(2303)
F=16  # clases finas ocultas
freq=r.dirichlet(np.ones(F)*3); freq=0.03+0.97*freq/1.0; freq/=freq.sum()
def particion(k):
    while True:
        lab=r.integers(0,k,F)
        if len(set(lab))==k: return lab
A=particion(8); B=particion(7)
# forzar algunos casos de equivalencia: una clase A = una clase B
N=3000; fine=r.choice(F,N,p=freq)
la=A[fine].copy(); lb=B[fine].copy()
ea=r.random(N)<0.04; la[ea]=r.integers(0,8,ea.sum())
eb=r.random(N)<0.04; lb[eb]=r.integers(0,7,eb.sum())
codA=[f"A{i+1}" for i in range(8)]; codB=[f"B{j+1}" for j in range(7)]
perm=r.permutation(N)
with open(os.path.join(D,"../publico/pixeles.csv"),"w") as f:
    f.write("pixel,clase_A,clase_B\n")
    for n,i in enumerate(perm): f.write(f"{n},{codA[la[i]]},{codB[lb[i]]}\n")
rel={}
for i in range(8):
    Si=set(np.where(A==i)[0])
    for j in range(7):
        Sj=set(np.where(B==j)[0])
        if not Si&Sj: v="disjunta"
        elif Si==Sj: v="equivalente"
        elif Si>Sj: v="mas_amplia"
        elif Si<Sj: v="mas_estrecha"
        else: v="solapada"
        rel[f"{codA[i]}|{codB[j]}"]=v
json.dump(rel,open(os.path.join(D,"relaciones.json"),"w"),indent=0)
from collections import Counter; print(Counter(rel.values()))
