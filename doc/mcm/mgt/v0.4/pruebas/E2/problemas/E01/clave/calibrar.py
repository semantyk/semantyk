"""Calibración de E01. Uso: python3 calibrar.py [--semillas N]

Referencias (solo datos públicos salvo el testigo):
- testigo: oráculo, y = α·x^β con los parámetros ocultos.
- identificable: modelo conjunto con lo declarado en el enunciado: y = α·x^β; A afín (a = G·x^β + o);
  B = h(y) con h(0)=0, h'(0)=1 y curvatura polinómica (cuadrática o cúbica, elegida por AIC). Ajuste
  conjunto por mínimos cuadrados ponderados con la varianza residual de cada instrumento.
- ingenua: ley de potencia ajustada en log–log a A y B juntos, como si ambos midieran y.
- extra: ley de potencia solo con B; solo con A.
"""
import os, json
import numpy as np
import pandas as pd
from scipy.optimize import least_squares

AQUI = os.path.dirname(os.path.abspath(__file__))


def referencias(pub):
    A = pd.read_csv(os.path.join(pub, "instrumento_A.csv"))
    B = pd.read_csv(os.path.join(pub, "instrumento_B.csv"))
    Z = pd.read_csv(os.path.join(pub, "zona_x.csv"))
    xz, ids = Z.x.values, list(Z.id)
    out = []

    def pack(nombre, rol, yv, rel_sd, nota):
        out.append((nombre, rol, dict(zip(ids, yv)), dict(zip(ids, np.abs(yv) * rel_sd + 1e-9)), nota))

    # ingenua: log-log conjunto
    X = np.r_[A.x, B.x]; Yv = np.r_[A.lectura, B.lectura]
    ok = Yv > 0
    p = np.polyfit(np.log(X[ok]), np.log(Yv[ok]), 1)
    pack("ingenua_loglog_A+B", "ingenua", np.exp(np.polyval(p, np.log(xz))), 0.1, "ley de potencia a A y B juntos")
    pB = np.polyfit(np.log(B.x), np.log(B.lectura), 1)
    pack("solo_B_loglog", "extra", np.exp(np.polyval(pB, np.log(xz))), 0.1, "solo B")
    # solo A con ley de potencia + desfase (sin ganancia)
    rA = least_squares(lambda t: t[0] * A.x.values ** t[1] + t[2] - A.lectura.values, [1, 0.7, 0]).x
    pack("solo_A_potencia+desfase", "extra", rA[0] * xz ** rA[1], 0.1, "solo A, quitando desfase")

    # identificable
    def ajuste(grado, w):
        def res(t):
            al, be, G, o = t[:4]; cs = t[4:]
            yA = G * A.x.values ** be + o
            yb = al * B.x.values ** be
            h = yb + sum(c * yb ** (k + 2) for k, c in enumerate(cs))
            return np.r_[(yA - A.lectura.values) / w[0], (h - B.lectura.values) / w[1]]
        t0 = [B.lectura.iloc[0] / B.x.iloc[0] ** rA[1], rA[1], rA[0], rA[2]] + [0.0] * (grado - 1)
        return least_squares(res, t0, x_scale="jac", max_nfev=20000)
    mejor = None
    for grado in (2, 3):
        w = [1.0, 1.0]
        for _ in range(3):
            r = ajuste(grado, w)
            nA = len(A); rr = r.fun * np.r_[np.full(nA, w[0]), np.full(len(B), w[1])]
            w = [np.std(rr[:nA]) + 1e-12, np.std(rr[nA:]) + 1e-12]
        rss = np.sum(r.fun ** 2); n = len(r.fun); k = len(r.x)
        aic = n * np.log(rss / n) + 2 * k
        if mejor is None or aic < mejor[0]:
            mejor = (aic, grado, r.x)
    _, grado, t = mejor
    pack("identificable_conjunto", "identificable", t[0] * xz ** t[1], 0.01,
         f"A afín (G, o) y B no lineal grado {grado} con h'(0)=1; y = α x^β ajustado en conjunto")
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
