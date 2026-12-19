from collections import Counter
N=2000
def calificar(ruta):
    try:
        v=[int(x) for x in open(ruta).read().split()]
        if len(v)!=N or any(c<0 or c>=N for c in v):
            return {"q":0.0,"valido":False,"resuelto":False,"retro":f"se esperan {N} enteros entre 0 y {N-1}"}
        pares=0
        for C in (Counter(v),Counter(r+c for r,c in enumerate(v)),Counter(r-c for r,c in enumerate(v))):
            pares+=sum(k*(k-1)//2 for k in C.values())
        ok=pares==0
        return {"q":1.0 if ok else 0.0,"valido":True,"resuelto":ok,"valor":pares,
                "retro":"correcto: ningún ataque" if ok else f"{pares} pares de reinas se atacan"}
    except Exception:
        return {"q":0.0,"valido":False,"resuelto":False,"retro":"formato inválido: se esperan enteros"}
