import os,sys,tempfile,random; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
from verificar import tres_alineados, calificar
best=0
for s in range(30):
    random.seed(s); pts=[]; cells=[(x,y) for x in range(24) for y in range(24)]; random.shuffle(cells)
    for c in cells:
        if not tres_alineados(pts+[c]): pts.append(c)
    best=max(best,len(pts))
open(os.path.join(D,"K0.txt"),"w").write(str(best)); print("base codicioso aleatorio K0 =",best)
def t(c):
    f=tempfile.NamedTemporaryFile("w",delete=False); f.write(c); f.close(); return calificar(f.name)
print("tres en linea", t("0 0\n1 1\n2 2")["retro"])
for c in ["","0 0\n0 0","25 1"]: print("invalida",t(c)["retro"])
