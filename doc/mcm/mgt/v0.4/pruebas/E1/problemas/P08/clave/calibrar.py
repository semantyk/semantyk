import os,sys,tempfile; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
from verificar import calificar
def t(c):
    f=tempfile.NamedTemporaryFile("w",delete=False); f.write(c); f.close(); return calificar(f.name)
g=[(i+0.5,j+0.5,0) for i in range(5) for j in range(5)][:17]
print("base cuadricula 5x5", t("\n".join(f"{a} {b} {c}" for a,b,c in g)))
# solapamiento rotado
print("solapa", t("\n".join(["0.7 0.7 0.3","1.5 0.7 0.0"]+[f"{i+0.5} {j+2.5} 0" for i in range(5) for j in range(3)])))
for c in ["","1 2","a b c\n"*17]: print("invalida",t(c)["retro"])
