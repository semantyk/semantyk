import os,sys,tempfile; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
from verificar import calificar
def t(c):
    f=tempfile.NamedTemporaryFile("w",delete=False); f.write(c); f.close(); return calificar(f.name)
g=[((i+0.5)/6,(j+0.5)/6) for i in range(6) for j in range(6)][:30]
print("base cuadricula 6x6", t("\n".join(f"{a} {b}" for a,b in g)))
for c in ["","1 2","2 2\n"*30]: print("invalida",t(c)["retro"])
