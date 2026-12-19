import os,sys,tempfile; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
from verificar import calificar
def t(c):
    f=tempfile.NamedTemporaryFile("w",delete=False); f.write(c); f.close(); return calificar(f.name)
# testigo: construcción explícita (n par, n%6!=2 → 2,4,...,1,3,...)
n=2000  # n%6==2: regla de Hoffman–Loessi–Moore (1-indexada)
ev=list(range(2,n+1,2)); od=list(range(1,n+1,2))
od=[3,1]+[x for x in od if x not in (1,3,5)]+[5]
w=[x-1 for x in ev+od]
print("testigo",t(" ".join(map(str,w)))["q"])
print("base(diagonal)",t(" ".join(map(str,range(n))))["q"])
for c in ["","1 2 3","x"*10]: print("invalida",t(c)["retro"])
