"""Calibración de E03. Uso: python3 calibrar.py [--semillas N]

Referencias (solo datos públicos salvo el testigo):
- testigo: encuesta estricta × (1 + razón S/C verdadera sin efecto regional).
- identificable: modelo log-lineal de la razón S/C contra rural e ln(ingreso), ajustado por mínimos
  cuadrados ponderados con dos tipos de dato: padrón/estricta (preciso) y (hogares − estricta)/estricta
  (ruidoso); predicción = estricta·(1 + razón), o estricta + padrón donde hay padrón.
- ingenua: la encuesta estricta tal cual (ignora la diferencia de definición).
- extra: factor global medio hogares/estricta; regresión lineal de la razón solo contra rural.
"""
import os, json
import numpy as np
import pandas as pd
from scipy.optimize import least_squares

AQUI = os.path.dirname(os.path.abspath(__file__))


def referencias(pub):
    G = pd.read_csv(os.path.join(pub, "regiones.csv")).set_index("region")
    H = pd.read_csv(os.path.join(pub, "encuesta_hogares.csv")).set_index("region").ocupados
    E = pd.read_csv(os.path.join(pub, "encuesta_establecimientos.csv")).set_index("region").ocupados
    P = pd.read_csv(os.path.join(pub, "padron_autoconsumo.csv")).set_index("region").productores_autoconsumo
    ids = list(pd.read_csv(os.path.join(pub, "zona_x.csv")).id)
    ez = E.loc[ids].values
    out = []

    def pack(nombre, rol, yv, rel, nota):
        out.append((nombre, rol, dict(zip(ids, yv)), dict(zip(ids, np.abs(yv) * rel)), nota))

    pack("ingenua_estricta_tal_cual", "ingenua", ez, 0.05, "estricta tal cual")
    f = (H / E.loc[H.index]).mean()
    pack("factor_global", "extra", ez * f, 0.05, "factor global")
    rH = ((H - E.loc[H.index]) / E.loc[H.index])
    p = np.polyfit(G.frac_rural.loc[H.index], rH.values, 1)
    pack("lineal_rural", "extra", ez * (1 + np.polyval(p, G.frac_rural.loc[ids].values)), 0.03, "lineal en rural")
    # identificable
    reg = list(H.index) + list(P.index)
    obs = np.r_[rH.values, (P / E.loc[P.index]).values]
    sig = np.r_[np.full(len(H), np.hypot(0.015, 0.004) * 1.1), 0.02 * (P / E.loc[P.index]).values + 1e-4]
    Xr, Xi = G.frac_rural.loc[reg].values, np.log(G.ingreso_mediano.loc[reg].values / 9.0)
    for _ in range(2):
        aj = least_squares(lambda b: (np.exp(b[0] + b[1] * Xr + b[2] * Xi) - obs) / sig, [np.log(0.05), 2.5, 0.0])
        m = np.exp(aj.x[0] + aj.x[1] * Xr + aj.x[2] * Xi)
        # añade la dispersión regional (log) estimada a la incertidumbre de cada dato
        res_log = np.log(np.clip(obs[len(H):], 1e-6, None)) - np.log(m[len(H):])
        su = max(np.sqrt(max(np.var(res_log) - 0.02 ** 2, 0)), 0.02)
        sig = np.sqrt(np.r_[np.full(len(H), np.hypot(0.015, 0.004) * 1.1), 0.02 * obs[len(H):] + 1e-4] ** 2 + (su * m) ** 2)
    b = aj.x
    rz = np.exp(b[0] + b[1] * G.frac_rural.loc[ids].values + b[2] * np.log(G.ingreso_mediano.loc[ids].values / 9.0))
    yv = ez * (1 + rz)
    for k, r in enumerate(ids):
        if r in P.index:
            yv[k] = E.loc[r] + P.loc[r]
    pack("identificable_razon_loglineal", "identificable", yv, 0.01, "razón S/C log-lineal en rural e ingreso")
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
