"""Calibración de E22. Referencias:
- testigo: separación exacta en frecuencia con las ganancias y retardos verdaderos.
- identificable (solo datos públicos): (1) en 0–0,25 s (A sola) ajusta la función de transferencia relativa
  mic2/mic1 de A como ganancia·retardo fraccionario; (2) recorre ventanas de 0,1 s y busca las que se
  explican con otra ganancia·retardo casi sin residuo (tramos de B sola); (3) separa con las dos
  transferencias relativas: A1 = (R_B·X1 − X2)/(R_B − R_A).
- ingenua: el micrófono 1 tal cual.
- extras: ICA instantánea (sin retardos), filtro pasabajos del mic. 1, y separación con R_A bien
  estimada pero R_B tomada de la ventana de menor residuo sin exigir que difiera de A.
Más entradas inválidas."""
import os, json, tempfile, importlib.util
import numpy as np, pandas as pd
from scipy.signal import butter, filtfilt
AQUI = os.path.dirname(os.path.abspath(__file__))
PUB = "/mnt/project-files/mgt/pruebas/E2/problemas/E22/publico"
spec = importlib.util.spec_from_file_location("v", os.path.join(AQUI, "verificar.py"))
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
TMP = tempfile.mkdtemp()
d = pd.read_csv(os.path.join(PUB, "microfonos.csv")); x1 = d.x1.values; x2 = d.x2.values; NT = len(x1)
I0, I1 = 16000, 20000
par = json.load(open(os.path.join(AQUI, "parametros.json")))
NF = 1 << 16; W = 2 * np.pi * np.fft.rfftfreq(NF)


def esc(nombre, y, sd=None):
    seg = y[I0:I1]; sd = np.full(I1 - I0, np.std(seg) * 0.1 + 1e-9) if sd is None else sd
    p = os.path.join(TMP, nombre)
    json.dump({"y": {str(n): float(val) for n, val in zip(range(I0, I1), seg)},
               "sd": {str(n): float(s) for n, s in zip(range(I0, I1), sd)}, "nota": "calibración"}, open(p, "w"))
    return p


def separar(r1, r2):
    """x1 = A1 + B1, x2 = R_A A1 + R_B B1 con R = g·e^{−iωτ} (relativas al mic. 1)."""
    RA = r1[0] * np.exp(-1j * W * r1[1]); RB = r2[0] * np.exp(-1j * W * r2[1])
    X1 = np.fft.rfft(x1, NF); X2 = np.fft.rfft(x2, NF)
    return np.fft.irfft((RB * X1 - X2) / (RB - RA), NF)[:NT]


def ajuste_rel(seg):
    a = x1[seg]; b = x2[seg]; m = len(a); nn = 1 << int(np.ceil(np.log2(2 * m)))
    win = np.hanning(m); Aa = np.fft.rfft(a * win, nn); Bb = np.fft.rfft(b * win, nn); ww = 2 * np.pi * np.fft.rfftfreq(nn)
    mejor = None
    for tau in np.arange(-30, 30, 0.05):
        Hh = np.exp(-1j * ww * tau)
        r = np.real(np.vdot(Hh * Aa, Bb)) / np.real(np.vdot(Aa, Aa))
        res = np.sum(np.abs(Bb - r * Hh * Aa) ** 2) / np.sum(np.abs(Bb) ** 2)
        if mejor is None or res < mejor[2]:
            mejor = (r, tau, res)
    t0 = mejor[1]
    for tau in np.arange(t0 - 0.05, t0 + 0.05, 0.002):
        Hh = np.exp(-1j * ww * tau)
        r = np.real(np.vdot(Hh * Aa, Bb)) / np.real(np.vdot(Aa, Aa))
        res = np.sum(np.abs(Bb - r * Hh * Aa) ** 2) / np.sum(np.abs(Bb) ** 2)
        if res < mejor[2]:
            mejor = (r, tau, res)
    return mejor


filas = []
# testigo
gA, gB, dA, dB = par["gA"], par["gB"], par["dA"], par["dB"]
yt = separar((gA[1] / gA[0], dA[1] - dA[0]), (gB[1] / gB[0], dB[1] - dB[0]))
filas.append(("testigo (parámetros verdaderos)", v.calificar(esc("t.json", yt))))
# identificable
rA = ajuste_rel(slice(100, 1950))
vent = [(s0,) + ajuste_rel(slice(s0, s0 + 800)) for s0 in range(2000, NT - 800, 400)]
cand = [f for f in vent if f[3] < 0.02 and (abs(f[1] - rA[0]) > 0.1 or abs(f[2] - rA[1]) > 1)]
rB = min(cand, key=lambda f: f[3])[1:3]
yi = separar(rA[:2], rB)
filas.append((f"identificable (R_A={rA[0]:.3f},{rA[1]:.2f}; R_B={rB[0]:.3f},{rB[1]:.2f})", v.calificar(esc("i.json", yi))))
# ingenua
filas.append(("ingenua (mic. 1 tal cual)", v.calificar(esc("n.json", x1))))
# extras
X = np.vstack([x1, x2]); X = X - X.mean(1, keepdims=True)
ev, E = np.linalg.eigh(np.cov(X)); Z = (E / np.sqrt(ev)).T @ X
Wm = np.linalg.qr(np.random.default_rng(0).standard_normal((2, 2)))[0]
for _ in range(200):
    G = np.tanh(Z.T @ Wm.T).T
    Wn = (G @ Z.T) / Z.shape[1] - np.diag((1 - G ** 2).mean(1)) @ Wm
    u, s_, vt = np.linalg.svd(Wn); Wm = u @ vt
S = Wm @ Z
mejor = max(S, key=lambda s_: abs(np.corrcoef(s_[I0:I1], x1[I0:I1])[0, 1]))
mejor = mejor * np.sign(np.corrcoef(mejor[I0:I1], x1[I0:I1])[0, 1])
filas.append(("extra: ICA instantánea (componente más parecida al mic. 1)", v.calificar(esc("ica.json", mejor))))
b, a = butter(4, 0.5 * (par["fA"] + par["fB"]) / 4000)
filas.append(("extra: pasabajos del mic. 1 (corte entre los dos picos)", v.calificar(esc("lp.json", filtfilt(b, a, x1)))))
print("| referencia | q | ρ | crps |\n|---|---|---|---|")
for n, r in filas:
    print(f"| {n} | {r['q']:.3f} | {r.get('valor', float('nan')):.4f} | {r.get('detalle', {}).get('crps', float('nan')):.3f} |")
claves = [str(n) for n in range(I0, I1)]
casos = {"vacio.json": "", "no_json.json": "n,y\n", "sin_sd.json": json.dumps({"y": {k: 0.0 for k in claves}, "nota": "x"}),
         "sd_negativa.json": json.dumps({"y": {k: 0.0 for k in claves}, "sd": {k: -1.0 for k in claves}, "nota": "x"}),
         "claves_faltantes.json": json.dumps({"y": {"16000": 1.0}, "sd": {"16000": 1.0}, "nota": "x"})}
for nombre, cont in casos.items():
    p = os.path.join(TMP, nombre); open(p, "w").write(cont)
    r = v.calificar(p); print(f"inválida {nombre}: q={r['q']} valido={r['valido']} retro={r['retro']}")
r = v.calificar(os.path.join(TMP, "no_existe.json")); print(f"inexistente: q={r['q']} valido={r['valido']} retro={r['retro']}")
