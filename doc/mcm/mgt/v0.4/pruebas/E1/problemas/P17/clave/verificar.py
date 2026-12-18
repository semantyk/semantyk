import os
D_=os.path.dirname(os.path.abspath(__file__))
def latino(L): return all(sorted(r)==list(range(10)) for r in L) and all(sorted(L[i][j] for i in range(10))==list(range(10)) for j in range(10))
def calificar(ruta):
    try:
        rows=[[int(v) for v in l.split()] for l in open(ruta).read().strip().splitlines() if l.strip()]
        if len(rows)!=20 or any(len(r)!=10 for r in rows): raise ValueError
        A,B=rows[:10],rows[10:]
        if not latino(A) or not latino(B): return {"q":0.0,"valido":False,"resuelto":False,"retro":"alguno de los dos no es cuadrado latino de orden 10 con símbolos 0 a 9"}
        d=len({(A[i][j],B[i][j]) for i in range(10) for j in range(10)})
        d0=int(open(os.path.join(D_,"D0.txt")).read())
        return {"q":max(0.0,min(1.0,(d-d0)/(100-d0))),"valido":True,"resuelto":d==100,"valor":d,"retro":f"válido; D = {d}"}
    except Exception:
        return {"q":0.0,"valido":False,"resuelto":False,"retro":"formato inválido: se esperan 20 líneas de 10 enteros"}
