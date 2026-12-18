import os,sys,tempfile; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
from verificar import calificar
A=[[(i+j)%10 for j in range(10)] for i in range(10)]
best=0
for a in range(10):
  for b in range(10):
    B=[[(a*i+b*j)%10 for j in range(10)] for i in range(10)]
    if all(sorted(r)==list(range(10)) for r in B) and all(sorted(B[i][j] for i in range(10))==list(range(10)) for j in range(10)):
        best=max(best,len({(A[i][j],B[i][j]) for i in range(10) for j in range(10)}))
open(os.path.join(D,"D0.txt"),"w").write(str(best)); print("base lineal D0 =",best)
def t(c):
    f=tempfile.NamedTemporaryFile("w",delete=False); f.write(c); f.close(); return calificar(f.name)
print("A,A", t("\n".join(" ".join(map(str,r)) for r in A+A)))
for c in ["","1 2","\n".join(["0 1 2 3 4 5 6 7 8 9"]*20)]: print("invalida",t(c)["retro"])
