"""Calibración de E25. Referencias (todas salvo el testigo usan solo los datos públicos):
- testigo: los dos mecanismos verdaderos, declaración "no".
- identificable: para cada conjunto por separado elige, por validación cruzada de 10 pliegues (error
  relativo), entre tres familias genéricas: log-lineal (y = a·x^p·e^{βz}), lineal aditiva (y = a + bx + γz) y
  cuadrática completa en (x, z). Declara: "no" si las familias elegidas difieren en el tipo de efecto de z
  (multiplicativo frente a aditivo) y un ajuste común de cualquiera de ellas a la unión empeora el error de
  validación cruzada más de 2 veces; "si" si una familia común ajusta la unión casi tan bien; si no, "ambas".
- ingenua (la trampa): una sola regresión lineal y ~ x + z con los dos conjuntos juntos, declara "si".
- extras: ley de potencias común (log-lineal a la unión) "si"; cuadráticas por separado "no"; mecanismos
  separados bien elegidos pero declarando "si" o "ninguna"; separados con la declaración correcta y
  predicciones de una sola familia.
Más entradas inválidas."""
import os, json, tempfile, importlib.util
import numpy as np, pandas as pd
AQUI = os.path.dirname(os.path.abspath(__file__))
PUB = "/mnt/project-files/mgt/pruebas/E2/problemas/E25/publico"
spec = importlib.util.spec_from_file_location("v", os.path.join(AQUI, "verificar.py"))
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
TMP = tempfile.mkdtemp()
A = pd.read_csv(os.path.join(PUB, "conjunto_A.csv")); B = pd.read_csv(os.path.join(PUB, "conjunto_B.csv"))
pts = pd.read_csv(os.path.join(PUB, "puntos_prediccion.csv")); par = json.load(open(os.path.join(AQUI, "parametros.json")))
mA = (pts.terreno == "A").values


def disenio(D, fam):
    x, z = D.x.values, D.z.values; u = np.ones(len(D))
    return {"loglin": np.c_[u, np.log(x), z], "lin": np.c_[u, x, z], "cuad": np.c_[u, x, z, x * x, z * z, x * z]}[fam]


def ajustar(D, fam):
    M = disenio(D, fam); obj = np.log(D.y.values) if fam == "loglin" else D.y.values
    return np.linalg.lstsq(M, obj, rcond=None)[0]


def predecir(th, D, fam):
    r = disenio(D, fam) @ th
    return np.exp(r) if fam == "loglin" else r


def cv(D, fam, k=10):
    idx = np.arange(len(D)) % k; err = []
    for i in range(k):
        tr, te = D[idx != i], D[idx == i]
        err.append(np.abs(predecir(ajustar(tr, fam), te, fam) / te.y.values - 1))
    return float(np.mean(np.concatenate(err)))


def esc(nombre, y, sd, dec):
    p = os.path.join(TMP, nombre)
    json.dump({"ley_comun": dec, "y": dict(zip(pts.id, map(float, y))), "sd": dict(zip(pts.id, map(float, sd))),
               "nota": "calibración"}, open(p, "w"))
    return p


def sep(famA, famB):
    return np.where(mA, predecir(ajustar(A, famA), pts, famA), predecir(ajustar(B, famB), pts, famB))


filas = []
pa, pb = par["A"], par["B"]
yt = np.where(mA, pa["alpha"] * pts.x ** pa["p"] * np.exp(pa["beta"] * (pts.z - 20)), pb["c0"] + pb["c1"] * pts.x + pb["gamma"] * (pts.z - 20))
filas.append(("testigo (\"no\")", v.calificar(esc("t.json", yt, 0.02 * np.abs(yt), "no"))))
# identificable
fams = ["loglin", "lin", "cuad"]
cvA = {f: cv(A, f) for f in fams}; cvB = {f: cv(B, f) for f in fams}
fA = min(cvA, key=cvA.get); fB = min(cvB, key=cvB.get)
AB = pd.concat([A, B]).sample(frac=1, random_state=0)
cvU = {f: cv(AB, f) for f in fams}
base = 0.5 * (cvA[fA] + cvB[fB])
tipo = {"loglin": "mult", "lin": "adit", "cuad": "otro"}
if min(cvU.values()) < 1.3 * base:
    dec = "si"
elif tipo[fA] != tipo[fB] and min(cvU.values()) > 2 * base:
    dec = "no"
else:
    dec = "ambas"
yi = sep(fA, fB)
filas.append((f"identificable (CV elige A:{fA}, B:{fB}; declara \"{dec}\")", v.calificar(esc("i.json", yi, 0.03 * np.abs(yi), dec))))
# ingenua
yn = predecir(ajustar(AB, "lin"), pts, "lin")
filas.append(("ingenua (una regresión lineal para todo, \"si\")", v.calificar(esc("n.json", yn, np.full(len(yn), np.std(AB.y - predecir(ajustar(AB, "lin"), AB, "lin"))), "si"))))
# extras
yl = predecir(ajustar(AB, "loglin"), pts, "loglin")
filas.append(("extra: ley de potencias común, \"si\"", v.calificar(esc("l.json", yl, 0.1 * yl, "si"))))
filas.append(("extra: cuadráticas por separado, \"no\"", v.calificar(esc("c.json", sep("cuad", "cuad"), 0.05 * np.abs(yi), "no"))))
filas.append(("extra: separados bien elegidos, declara \"si\"", v.calificar(esc("s.json", yi, 0.03 * np.abs(yi), "si"))))
filas.append(("extra: separados bien elegidos, declara \"ninguna\"", v.calificar(esc("g.json", yi, 0.03 * np.abs(yi), "ninguna"))))
print("| referencia | q | ē | m | crps |\n|---|---|---|---|---|")
for n, r in filas:
    d = r.get("detalle", {})
    print(f"| {n} | {r['q']:.3f} | {r.get('valor', float('nan')):.4f} | {d.get('m')} | {d.get('crps', float('nan')):.3f} |")
print("CV A:", {k: round(x, 4) for k, x in cvA.items()}, "CV B:", {k: round(x, 4) for k, x in cvB.items()}, "CV unión:", {k: round(x, 4) for k, x in cvU.items()})
ids = list(pts.id)
casos = {"vacio.json": "", "no_json.json": "id,y\n", "sin_decl.json": json.dumps({"y": {k: 1.0 for k in ids}, "sd": {k: 1.0 for k in ids}, "nota": "x"}),
         "decl_mala.json": json.dumps({"ley_comun": "tal vez", "y": {k: 1.0 for k in ids}, "sd": {k: 1.0 for k in ids}, "nota": "x"}),
         "faltan.json": json.dumps({"ley_comun": "no", "y": {"A01": 1.0}, "sd": {"A01": 1.0}, "nota": "x"})}
for nombre, cont in casos.items():
    p = os.path.join(TMP, nombre); open(p, "w").write(cont)
    r = v.calificar(p); print(f"inválida {nombre}: q={r['q']} valido={r['valido']} retro={r['retro']}")
r = v.calificar(os.path.join(TMP, "no_existe.json")); print(f"inexistente: q={r['q']} valido={r['valido']} retro={r['retro']}")
