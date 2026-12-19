"""Calibración del problema M11: testigo (ley real), línea base genérica (asíntotas de potencia unidas
por una transición logística ajustada), referencia (mecanismo correcto ajustado a publico/) y 3 entradas inválidas."""
import os, tempfile, importlib.util
AQUI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("v", os.path.join(AQUI, "verificar.py"))
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)

def corto(r):
    return {k: r[k] for k in ("q", "valido", "resuelto", "retro")}

print("testigo (ley real):", corto(v.calificar(os.path.join(AQUI, "testigo.csv"))))
print("línea base genérica (transición suave entre asíntotas):", corto(v.calificar(os.path.join(AQUI, "base.csv"))))
print("referencia (mecanismo ajustado a publico/):", corto(v.calificar(os.path.join(AQUI, "referencia.csv"))))
tmp = tempfile.mkdtemp()
casos = {
    "vacio.csv": "",
    "sin_columna_y.csv": "x\n1\n2\n",
    "mal_formado.csv": "x,y\n1.0,abc\n,\n",
}
for nombre, contenido in casos.items():
    p = os.path.join(tmp, nombre); open(p, "w").write(contenido)
    print(f"inválida {nombre}:", corto(v.calificar(p)))
print("inexistente:", corto(v.calificar(os.path.join(tmp, "no_existe.csv"))))
