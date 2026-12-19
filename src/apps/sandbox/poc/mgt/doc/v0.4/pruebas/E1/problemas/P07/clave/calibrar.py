import os,sys,tempfile,json; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
from verificar import calificar
v=json.load(open(D+"/verdad.json"))
def t(c):
    f=tempfile.NamedTemporaryFile("w",delete=False,suffix=".csv"); f.write(c); f.close(); return calificar(f.name)
print("testigo",t("id,temperatura_C,precipitacion_mm\n"+"\n".join(f"{k},{a},{b}" for k,(a,b) in v.items()))["q"])
print("base (sin convertir unidades: 0)",t("id,temperatura_C,precipitacion_mm\n"+"\n".join(f"{k},0,0" for k in v))["q"])
for c in ["","id\n1","x"]: print("invalida",t(c)["retro"])
