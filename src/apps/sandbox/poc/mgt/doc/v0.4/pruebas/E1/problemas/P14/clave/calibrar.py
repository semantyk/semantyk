"""Calibración del problema M08: testigo (verdad), línea base genérica, referencia (solo datos públicos)
y 3 entradas inválidas.
Línea base genérica: convertir B a mg/L; ND de A = 0; promedio de laboratorios por muestra;
alerta si > T; media anual = promedio de los valores disponibles del sitio en el año."""
import os, json, tempfile, importlib.util
AQUI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("v", os.path.join(AQUI, "verificar.py"))
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)

def corto(r):
    d = {k: r[k] for k in ("q", "valido", "resuelto", "retro")}
    if "detalle" in r:
        d["F1"] = round(r["detalle"]["f1_alertas"], 3); d["err_medias"] = round(r["detalle"]["err_rel_medio_medias"], 3)
    return d

print("testigo (verdad):", corto(v.calificar(os.path.join(AQUI, "testigo.json"))))
print("línea base genérica:", corto(v.calificar(os.path.join(AQUI, "base.json"))))
print("referencia (solo publico/):", corto(v.calificar(os.path.join(AQUI, "referencia.json"))))
tmp = tempfile.mkdtemp()
t = json.load(open(os.path.join(AQUI, "testigo.json")))
casos = {
    "vacio.json": "",
    "sin_medias.json": json.dumps({"alertas": t["alertas"]}),
    "alertas_incompletas.json": json.dumps({"alertas": t["alertas"][:-1], "medias": t["medias"]}),
}
for nombre, contenido in casos.items():
    p = os.path.join(tmp, nombre); open(p, "w").write(contenido)
    print(f"inválida {nombre}:", corto(v.calificar(p)))
print("inexistente:", corto(v.calificar(os.path.join(tmp, "no_existe.json"))))
