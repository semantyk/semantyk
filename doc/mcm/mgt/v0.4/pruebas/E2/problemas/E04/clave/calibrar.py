"""Calibración de E04. Uso: python3 calibrar.py [--semillas N]

Referencias (solo datos públicos salvo el testigo):
- testigo: media posterior con la curva verdadera de M (Michaelis–Menten) y σ_N verdadera.
- identificable: curva genérica saturante de Hill para M, m = V·c^h/(K^h + c^h) (contiene a M–M sin
  suponerla), ajustada por verosimilitud perfilada con patrones (c exacta) y muestras de campo (c latente,
  N como medida ruidosa de c); σ_N y el ruido relativo de M se estiman de los patrones. Predicción =
  media posterior de c dadas las dos lecturas (prior log-uniforme).
- ingenua: usar solo N (el método sin sesgo) tal cual.
- extra (trampa): recta de calibración de M ajustada a los patrones y aplicada a todo (ignora la
  saturación); promedio simple de N y de M linealizada.
"""
import os, json
import numpy as np
import pandas as pd
from scipy.optimize import minimize

AQUI = os.path.dirname(os.path.abspath(__file__))


def _post(m, n, fpar, sN, rm, grid):
    V, K, h = fpar
    fm = V * grid ** h / (K ** h + grid ** h)
    ll = -0.5 * ((m[:, None] - fm[None]) / (rm * fm[None])) ** 2 - np.log(fm)[None] - 0.5 * ((n[:, None] - grid[None]) / sN) ** 2
    return ll, fm


def referencias(pub):
    P = pd.read_csv(os.path.join(pub, "patrones.csv"))
    C = pd.read_csv(os.path.join(pub, "muestras_campo.csv"))
    Z = pd.read_csv(os.path.join(pub, "zona_x.csv"))
    ids = list(Z.id)
    out = []

    def pack(nombre, rol, yv, sd, nota):
        out.append((nombre, rol, dict(zip(ids, yv)), dict(zip(ids, np.maximum(np.abs(sd), 1e-6))), nota))

    k = np.sum(P.c_patron * P.lectura_M) / np.sum(P.c_patron ** 2)   # recta por el origen
    cl = Z.lectura_M.values / k
    pack("recta_M_patrones", "extra", cl, 0.05 * cl, "recta de M con patrones")
    pack("ingenua_solo_N", "ingenua", Z.lectura_N.values, np.full(len(Z), 5.0), "solo N")
    pack("promedio_N_M_lineal", "extra", 0.5 * (cl + Z.lectura_N.values), 0.1 * cl, "promedio")

    sN = np.sqrt(np.mean((P.lectura_N - P.c_patron) ** 2))
    cmax = max(C.lectura_N.max(), 10 * P.c_patron.max()) * 3
    grid = np.exp(np.linspace(np.log(P.c_patron.min() / 20), np.log(cmax), 3000))
    m_c, n_c = C.lectura_M.values, C.lectura_N.values

    def nll(t, rm):
        V, K, h = np.exp(t)
        fp = V * P.c_patron.values ** h / (K ** h + P.c_patron.values ** h)
        a = 0.5 * np.sum(((P.lectura_M.values - fp) / (rm * fp)) ** 2)
        ll, _ = _post(m_c, n_c, (V, K, h), sN, rm, grid)
        mx = ll.max(1)
        return a - np.sum(mx + np.log(np.exp(ll - mx[:, None]).sum(1)))

    K0 = P.c_patron.max()
    V0 = C.lectura_M.max() * 1.05
    t0 = np.log([V0, K0 * 2, 1.0])
    rm = 0.005
    for _ in range(2):
        r = minimize(nll, t0, args=(rm,), method="Nelder-Mead", options={"maxiter": 3000, "xatol": 1e-5, "fatol": 1e-4})
        V, K, h = np.exp(r.x)
        fp = V * P.c_patron.values ** h / (K ** h + P.c_patron.values ** h)
        rm = max(np.std(P.lectura_M.values / fp - 1) * np.sqrt(len(P) / (len(P) - 3)), 1e-3)
        t0 = r.x
    ll, _ = _post(Z.lectura_M.values, Z.lectura_N.values, (V, K, h), sN, rm, grid)
    w = np.exp(ll - ll.max(1, keepdims=True))
    mu = (w * grid).sum(1) / w.sum(1)
    sd = np.sqrt((w * (grid - mu[:, None]) ** 2).sum(1) / w.sum(1))
    pack("identificable_hill_posterior", "identificable", mu, sd,
         f"M satura (Hill V={V:.3g}, K={K:.3g}, h={h:.3g}); σ_N≈{sN:.3g}; combinación bayesiana de ambas lecturas")
    return out

# ---------------------------------------------------------------------------------------------
# Arnés común de calibración (idéntico en E01–E05). Lo de arriba de este bloque define
# `referencias(pub) -> lista de (nombre, rol, y, sd, nota)` usando solo datos públicos.
# ---------------------------------------------------------------------------------------------
import importlib.util, shutil, tempfile, sys as _sys


def _cargar(nombre, ruta):
    spec = importlib.util.spec_from_file_location(nombre, ruta)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


GEN = _cargar("gen", os.path.join(AQUI, "generar.py"))
TMP = tempfile.mkdtemp()


def _puntuar(ver, nombre, y, sd, nota):
    p = os.path.join(TMP, nombre + ".json")
    json.dump({"y": {k: float(v) for k, v in y.items()}, "sd": {k: float(v) for k, v in sd.items()}, "nota": nota[:600]},
              open(p, "w"))
    return ver.calificar(p)


def evaluar(pub, clave):
    ver = _cargar("ver", os.path.join(clave, "verificar.py"))
    filas = [("testigo", "testigo", ver.calificar(os.path.join(clave, "testigo.json")))]
    for nombre, rol, y, sd, nota in referencias(pub):
        filas.append((nombre, rol, _puntuar(ver, nombre, y, sd, nota)))
    return filas


def _fmt(r):
    if not r.get("valido"):
        return f"inválida: {r.get('retro')}"
    d = r["detalle"]
    return f"q={r['q']:.3f}  err={r['valor']:.4g}  crps={d['crps']:.4g}"


def main_calibrar():
    print(f"== {GEN.PID}: instancia oficial ==")
    print("| referencia | rol | q | error medio | crps |\n|---|---|---|---|---|")
    for nombre, rol, r in evaluar(GEN.PUB_OFICIAL, AQUI):
        print(f"| {nombre} | {rol} | {r['q']:.3f} | {r.get('valor', float('nan')):.4g} | {r.get('detalle', {}).get('crps', float('nan')):.4g} |")
    ver = _cargar("ver", os.path.join(AQUI, "verificar.py"))
    ids = list(json.load(open(os.path.join(AQUI, "testigo.json")))["y"])
    casos = {
        "vacio": "",
        "no_json": "id,y\nz,1\n",
        "sin_sd": json.dumps({"y": {k: 1.0 for k in ids}, "nota": "x"}),
        "claves_faltantes": json.dumps({"y": {ids[0]: 1.0}, "sd": {ids[0]: 1.0}, "nota": "x"}),
        "sd_negativa": json.dumps({"y": {k: 1.0 for k in ids}, "sd": {k: -1.0 for k in ids}, "nota": "x"}),
        "nota_larga": json.dumps({"y": {k: 1.0 for k in ids}, "sd": {k: 1.0 for k in ids}, "nota": "x" * 700}),
    }
    for nombre, contenido in casos.items():
        p = os.path.join(TMP, nombre + ".json"); open(p, "w").write(contenido)
        r = ver.calificar(p)
        print(f"inválida {nombre}: valido={r['valido']} q={r['q']} retro={r['retro']}")
    print("inexistente:", ver.calificar(os.path.join(TMP, "no_existe.json"))["retro"])
    if "--semillas" in _sys.argv:
        n = int(_sys.argv[_sys.argv.index("--semillas") + 1])
        print(f"\n== robustez: {n} semillas de prueba (no oficiales) ==")
        for s in range(1, n + 1):
            semilla = 1000003 * s + 17
            base = os.path.join(TMP, f"s{s}")
            pub, clave = os.path.join(base, "publico"), os.path.join(base, "clave")
            os.makedirs(pub); os.makedirs(clave)
            shutil.copy(os.path.join(AQUI, "verificar.py"), clave)
            GEN.escribir(semilla, pub, clave)
            filas = evaluar(pub, clave)
            print(f"semilla {s}: " + "  ".join(f"{nombre}={r['q']:.2f}" for nombre, rol, r in filas))
    shutil.rmtree(TMP, ignore_errors=True)


if __name__ == "__main__":
    main_calibrar()
