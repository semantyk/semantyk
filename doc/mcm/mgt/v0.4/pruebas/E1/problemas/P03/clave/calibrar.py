import os,sys,json,tempfile,csv; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
from collections import Counter
from verificar import calificar
def t(obj):
    f=tempfile.NamedTemporaryFile("w",delete=False,suffix=".json"); f.write(obj if isinstance(obj,str) else json.dumps(obj)); f.close(); return f.name
rows=list(csv.DictReader(open(os.path.join(D,"../publico/pixeles.csv"))))
c=Counter((r["clase_A"],r["clase_B"]) for r in rows); na=Counter(r["clase_A"] for r in rows)
# línea base genérica: 'solapada' si el par tiene más del 5 % de los píxeles de Ai
base={f"A{i}|B{j}":("solapada" if c[(f"A{i}",f"B{j}")]>0.05*na[f"A{i}"] else "disjunta") for i in range(1,9) for j in range(1,8)}
fb=calificar(t(base),crudo=True)["q"]; open(os.path.join(D,"F1_base.txt"),"w").write(str(fb)); print("F1 base",fb)
print("testigo q",calificar(os.path.join(D,"relaciones.json"))["q"])
print("base q",calificar(t(base))["q"])
for x in ["","{}",'{"A1|B1":"x"}']: print("invalida",calificar(t(x))["retro"])
