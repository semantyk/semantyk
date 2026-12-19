import os,sys,json,tempfile; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
from verificar import calificar
def t(c):
    f=tempfile.NamedTemporaryFile("w",delete=False,suffix=".json"); f.write(c); f.close(); return calificar(f.name)
print("testigo",calificar(os.path.join(D,"testigo.json"))["q"])
print("base(vacio)",t("[]")["q"])
for c in ["", "{", "[1,1]", "[\"a\"]"]: print("invalida",repr(c),t(c)["retro"])
