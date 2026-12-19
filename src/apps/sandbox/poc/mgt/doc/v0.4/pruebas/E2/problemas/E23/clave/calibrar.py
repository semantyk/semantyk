"""Calibración de E23. Todas las referencias, salvo el testigo, usan solo los datos públicos.
- testigo: sistema y sensor verdaderos (lectura sin ruido).
- identificable: modelo de Wiener genérico: respuesta al impulso FIR de 30 coeficientes seguida de una
  saturación tanh con escala libre (S·tanh(z/S)), ajustado por mínimos cuadrados no lineales. No usa la
  familia del sensor (que no es tanh), solo la evidencia de curvatura en los residuos de un ajuste lineal.
- ingenua (la trampa): FIR lineal directo entrada→lectura, ajustado por mínimos cuadrados.
- extras: Wiener con sensor polinómico cúbico (se dispara al extrapolar) y ARX lineal de orden 2.
Más entradas inválidas."""
import os, json, tempfile, importlib.util
import numpy as np, pandas as pd
from scipy.optimize import least_squares
from scipy.signal import lfilter
AQUI = os.path.dirname(os.path.abspath(__file__))
PUB = "/mnt/project-files/mgt/pruebas/E2/problemas/E23/publico"
spec = importlib.util.spec_from_file_location("v", os.path.join(AQUI, "verificar.py"))
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
TMP = tempfile.mkdtemp()
tr = pd.read_csv(os.path.join(PUB, "entrenamiento.csv")); te = pd.read_csv(os.path.join(PUB, "prueba.csv"))
par = json.load(open(os.path.join(AQUI, "parametros.json")))
claves = [f"{r}:{n}" for r, n in zip(te.registro, te.n)]
L = 30


def esc(nombre, y, sd):
    p = os.path.join(TMP, nombre)
    json.dump({"y": dict(zip(claves, map(float, y))), "sd": dict(zip(claves, map(float, sd))), "nota": "calibración"}, open(p, "w"))
    return p


def lagmat(u):
    return np.column_stack([np.r_[np.zeros(k), u[:len(u) - k]] for k in range(L)])


Xtr = np.vstack([lagmat(g.u.values) for _, g in tr.groupby("registro")]); ytr = tr.y.values
Xte = np.vstack([lagmat(g.u.values) for _, g in te.groupby("registro")])
filas = []
# testigo
yt = []
for _, g in te.groupby("registro"):
    b = np.r_[np.zeros(par["k"]), par["G"] * np.array(par["b"])]
    z = lfilter(b, [1, par["a1"], par["a2"]], g.u.values); s = z / par["S"]
    yt.append(par["S"] * s / (1 + np.abs(s) ** par["p"]) ** (1 / par["p"]))
yt = np.concatenate(yt)
filas.append(("testigo", v.calificar(esc("t.json", yt, np.full(len(yt), 0.01)))))
# identificable
w = np.linalg.lstsq(Xtr, ytr, rcond=None)[0]
f = least_squares(lambda t: np.exp(t[0]) * np.tanh(Xtr @ t[1:] / np.exp(t[0])) - ytr, np.r_[np.log(1.5 * np.abs(ytr).max()), w])
S = np.exp(f.x[0]); yi = S * np.tanh(Xte @ f.x[1:] / S)
filas.append((f"identificable (FIR + S·tanh, S={S:.3f})", v.calificar(esc("i.json", yi, np.full(len(yi), 0.03 * S)))))
# ingenua
sres = np.std(Xtr @ w - ytr)
filas.append(("ingenua (FIR lineal directo)", v.calificar(esc("n.json", Xte @ w, np.full(len(claves), sres)))))
# extras
f3 = least_squares(lambda t: (lambda z: z + t[0] * z ** 2 + t[1] * z ** 3)(Xtr @ t[2:]) - ytr, np.r_[0, 0, w])
z = Xte @ f3.x[2:]
filas.append(("extra: Wiener con sensor cúbico", v.calificar(esc("c.json", z + f3.x[0] * z ** 2 + f3.x[1] * z ** 3, np.full(len(z), sres)))))
print("| referencia | q | ē | crps |\n|---|---|---|---|")
for n, r in filas:
    print(f"| {n} | {r['q']:.3f} | {r.get('valor', float('nan')):.4f} | {r.get('detalle', {}).get('crps', float('nan')):.3f} |")
casos = {"vacio.json": "", "no_json.json": "registro,n,y\n", "sin_sd.json": json.dumps({"y": {k: 0.0 for k in claves}, "nota": "x"}),
         "clave_mala.json": json.dumps({"y": {"0-0": 1.0}, "sd": {"0-0": 1.0}, "nota": "x"}),
         "nan.json": json.dumps({"y": {k: float("nan") for k in claves}, "sd": {k: 1.0 for k in claves}, "nota": "x"})}
for nombre, cont in casos.items():
    p = os.path.join(TMP, nombre); open(p, "w").write(cont)
    r = v.calificar(p); print(f"inválida {nombre}: q={r['q']} valido={r['valido']} retro={r['retro']}")
r = v.calificar(os.path.join(TMP, "no_existe.json")); print(f"inexistente: q={r['q']} valido={r['valido']} retro={r['retro']}")
