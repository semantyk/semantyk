"""Calibración de E05. Uso: python3 calibrar.py [--semillas N]

Referencias (solo datos públicos salvo el testigo):
- testigo: invierte el reloj A con su desfase y deriva verdaderos (oráculo).
- identificable: desfase grueso por histograma de diferencias A − B entre eventos del mismo tipo en las
  primeras 2 h; luego emparejamiento progresivo (vecino más cercano del mismo tipo con tolerancia que se
  achica) y ajuste robusto de lectura_A = o + (1 + d)·hora_B sobre ventanas crecientes; se invierte.
- ingenua: desfase constante estimado al inicio (primeras 2 h), sin deriva.
- extra: lectura de A tal cual; desfase constante = mediana de las diferencias emparejadas en toda la serie.
"""
import os, json
import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))


def _desfase_grueso(A, B, ventana=7200.0):
    a0 = A.lectura_A.min()
    sa = A[A.lectura_A < a0 + ventana]
    sb = B[B.hora_B < ventana + 6000]
    difs = []
    for t in "PQRSU":
        x = sa.lectura_A[sa.tipo == t].values; y = sb.hora_B[sb.tipo == t].values
        difs.append((x[:, None] - y[None]).ravel())
    d = np.concatenate(difs)
    d = d[np.abs(d) < 8000]
    h, e = np.histogram(d, bins=np.arange(-8000, 8000.5, 0.5))
    k = np.argmax(h)
    sel = d[(d > e[k] - 1) & (d < e[k + 1] + 1)]
    return float(np.median(sel))


def _emparejar(A, B, o, d, tol):
    """Para cada evento de A, el evento de B del mismo tipo más cercano en la escala B; devuelve pares."""
    pa, pb = [], []
    for t in "PQRSU":
        x = A.lectura_A[A.tipo == t].values; y = np.sort(B.hora_B[B.tipo == t].values)
        xb = (x - o) / (1 + d)
        j = np.clip(np.searchsorted(y, xb), 1, len(y) - 1)
        izq, der = y[j - 1], y[j]
        cerca = np.where(np.abs(xb - izq) < np.abs(der - xb), izq, der)
        ok = np.abs(cerca - xb) < tol
        pa.append(x[ok]); pb.append(cerca[ok])
    return np.concatenate(pa), np.concatenate(pb)


def referencias(pub):
    A = pd.read_csv(os.path.join(pub, "registro_A.csv"))
    B = pd.read_csv(os.path.join(pub, "registro_B.csv"))
    Z = pd.read_csv(os.path.join(pub, "zona_x.csv"))
    ids, za = list(Z.id), Z.lectura_A.values
    out = []

    def pack(nombre, rol, yv, sd, nota):
        out.append((nombre, rol, dict(zip(ids, yv)), dict(zip(ids, np.full(len(ids), sd))), nota))

    pack("A_tal_cual", "extra", za, 10.0, "A tal cual")
    o0 = _desfase_grueso(A, B)
    pack("ingenua_desfase_inicial", "ingenua", za - o0, 3.0, "desfase constante del inicio")
    pa, pb = _emparejar(A, B, o0, 0.0, 5.0)
    om = np.median(pa - pb)
    pack("desfase_mediana_global", "extra", za - om, 3.0, "desfase constante global")
    # identificable: ventanas crecientes
    o, d = o0, 0.0
    for horas in (4, 8, 16, 24, 36, 48, 48, 48):
        sub = A[A.lectura_A < A.lectura_A.min() + horas * 3600]
        tol = 2.0 if horas < 48 else 0.2
        pa, pb = _emparejar(sub, B, o, d, tol)
        for _ in range(3):
            X = np.c_[np.ones_like(pb), pb]
            c = np.linalg.lstsq(X, pa, rcond=None)[0]
            r = pa - X @ c
            keep = np.abs(r - np.median(r)) < max(5 * np.median(np.abs(r - np.median(r))), 0.005)
            pa, pb = pa[keep], pb[keep]
        o, d = c[0], c[1] - 1
    pack("identificable_emparejar_y_ajustar", "identificable", (za - o) / (1 + d), 0.1,
         f"A = o + (1+d)·B con o={o:.3f} s, d={d * 1e6:.1f} ppm, por emparejamiento progresivo")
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
