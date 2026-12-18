import os,sys,tempfile; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
from verificar import calificar
def t(c):
    f=tempfile.NamedTemporaryFile("w",delete=False); f.write(c); f.close(); return calificar(f.name)
print("testigo",t('{"veredicto":"sin_C","justificacion":"en x de 4 a 5 las series difieren mucho más que el ruido"}')["q"])
print("base (C)",t('{"veredicto":"C","justificacion":"ajuste","prediccion":'+str([1.0]*13)+'}')["q"])
for c in ["","{}",'{"veredicto":"C"}']: print("invalida",t(c)["retro"])
