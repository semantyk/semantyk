"""Calibración de E02. Uso: python3 calibrar.py [--semillas N]

Referencias (solo datos públicos salvo el testigo):
- testigo: A menos la deriva verdadera (oráculo).
- identificable: regresión lineal de A − B contra el día en los días comunes (pendiente = deriva relativa,
  B se supone estable); el nivel absoluto se fija con las 6 referencias: δ0 = media(A − patrón − d̂·día).
- ingenua: usar A tal cual (es la única estación con dato en la zona).
- extra: A con desfase constante respecto a B; A con desfase constante respecto a las referencias;
  A con tendencia lineal ajustada solo a las referencias (extrapolada).
"""
import os, json
import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))


def referencias(pub):
    E = pd.read_csv(os.path.join(pub, "estaciones.csv")).set_index("dia")
    R = pd.read_csv(os.path.join(pub, "referencias.csv"))
    Z = pd.read_csv(os.path.join(pub, "zona_x.csv"))
    ids, dz = list(Z.id), Z.dia.values
    az = E.A.loc[dz].values
    out = []

    def pack(nombre, rol, yv, sd, nota):
        out.append((nombre, rol, dict(zip(ids, yv)), dict(zip(ids, np.full(len(ids), sd))), nota))

    pack("ingenua_A_tal_cual", "ingenua", az, 0.3, "A tal cual")
    com = E.dropna()
    pack("A_menos_desfase_B", "extra", az - (com.A - com.B).mean(), 0.3, "A ajustada a B con desfase constante")
    aR = E.A.loc[R.dia].values
    pack("A_menos_desfase_ref", "extra", az - np.mean(aR - R.valor_patron), 0.3, "desfase constante con referencias")
    p = np.polyfit(R.dia, aR - R.valor_patron, 1)
    pack("A_tendencia_solo_ref", "extra", az - np.polyval(p, dz), 0.3, "tendencia de A con referencias")
    pd_ = np.polyfit(com.index.values, (com.A - com.B).values, 1)
    dhat = pd_[0]
    d0 = np.mean(aR - R.valor_patron - dhat * R.dia.values)
    pack("identificable_deriva_AB+ref", "identificable", az - d0 - dhat * dz, 0.06,
         f"A deriva {dhat * 729:.2f} °C en 2 años respecto a B; nivel fijado con referencias")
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
