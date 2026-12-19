import os,sys,tempfile; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
from verificar import calificar
def t(c):
    f=tempfile.NamedTemporaryFile("w",delete=False); f.write(c); f.close(); return calificar(f.name)
# testigo parcial: multiplicativa completa (Liouville mod 3 modificado) para comprobar el verificador
def lam(n):
    # carácter mod 3 con x_3 = -1  (discrepancia baja conocida)
    v=1
    while n%3==0: n//=3; v=-v
    return v*(1 if n%3==1 else -1)
x=[lam(i) for i in range(1,2000)]
print("multiplicativa mod 3:", t(" ".join(map(str,x))))
print("base L0 =", open(os.path.join(D,"L0.txt")).read())
for c in ["","2 1","a"]: print("invalida",t(c)["retro"])
