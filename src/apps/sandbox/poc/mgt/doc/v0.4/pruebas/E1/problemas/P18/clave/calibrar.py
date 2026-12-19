"""Calibración del problema 5.2: testigo (enlace verdadero), línea base sin enlazar y 3 entradas inválidas."""
import os, tempfile, importlib.util
AQUI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("v", os.path.join(AQUI, "verificar.py"))
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)

def corto(r):
    return {k: r[k] for k in ("q", "valido", "resuelto", "retro")}

print("testigo (modelo oculto):", corto(v.calificar(os.path.join(AQUI, "testigo.json"))))
print("línea base (sin enlazar las vistas):", corto(v.calificar(os.path.join(AQUI, "base.json"))))
tmp = tempfile.mkdtemp()
casos = {
    "vacio.json": "",
    "no_json.json": "Q1: 3\nQ2: 4",
    "claves_faltantes.json": '{"Q1": 3, "Q2": 4}',
}
for nombre, contenido in casos.items():
    p = os.path.join(tmp, nombre); open(p, "w").write(contenido)
    print(f"inválida {nombre}:", corto(v.calificar(p)))
p = os.path.join(tmp, "lista.json"); open(p, "w").write("[1,2,3]")
print("inválida lista.json:", corto(v.calificar(p)))
print("inexistente:", corto(v.calificar(os.path.join(tmp, "no_existe.json"))))
