#!/usr/bin/env python3
"""Generador reproducible del problema M11 (ley oculta con mecanismo de dos variables acopladas).
Uso: python3 generar.py   -> usa clave/semilla.txt (la crea con secrets si no existe)
Escribe: publico/{enunciado.md, regimen_bajo.csv, regimen_alto.csv, zona_x.csv}
         clave/{ley.json, zona_real.csv, testigo.csv, base.csv, referencia.csv}

Línea base genérica (documentada aquí y en ley.json, no en publico/): ajustar una ley de potencias
a la mitad exterior de cada régimen (asíntotas) y unirlas con una transición logística suave en
log x cuyo centro y pendiente se ajustan a todos los datos medidos de y.
Referencia: ajuste del mecanismo correcto a los datos públicos (y, z), multiarranque.
"""
import os, json, secrets
import numpy as np
from scipy.optimize import least_squares
import importlib.util

AQUI = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(os.path.dirname(AQUI), "publico")
SEM = os.path.join(AQUI, "semilla.txt")
_spec = importlib.util.spec_from_file_location("mecanismos", os.path.join(AQUI, "mecanismos.py"))
mec = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(mec)

N_BAJO, N_ALTO, N_ZONA = 40, 40, 25
RUIDO = 0.01
ERR_BASE_MIN = 0.55     # la línea base genérica debe quedar con q <= 0,45
Q_REF_MIN = 0.90        # el mecanismo correcto, ajustado a los datos públicos, debe resolverlo


def sig(v, n=6):
    return float(f"{v:.{n}g}")


def base(xb, yb, xa, ya, xz):
    lxb, lyb, lxa, lya = np.log(xb), np.log(yb), np.log(xa), np.log(ya)
    ib = np.argsort(lxb)[: len(lxb) // 2]; ia = np.argsort(lxa)[len(lxa) // 2:]
    pb = np.polyfit(lxb[ib], lyb[ib], 1); pa = np.polyfit(lxa[ia], lya[ia], 1)
    X = np.concatenate([lxb, lxa]); Y = np.concatenate([lyb, lya])
    mejor = None
    for c in np.linspace(lxb.max(), lxa.min(), 61):
        for s in np.geomspace(0.3, 30, 41):
            w = 1 / (1 + np.exp(s * (X - c)))
            e = np.sum((w * np.polyval(pb, X) + (1 - w) * np.polyval(pa, X) - Y)**2)
            if mejor is None or e < mejor[0]:
                mejor = (e, c, s)
    _, c, s = mejor
    L = np.log(xz); w = 1 / (1 + np.exp(s * (L - c)))
    return np.exp(w * np.polyval(pb, L) + (1 - w) * np.polyval(pa, L))


def referencia(nombre, xb, yb, zb, xa, ya, za, xz, rng):
    claves = mec.CLAVES[nombre]; tz = mec.TIPO_Z[nombre]
    X = np.concatenate([xb, xa]); Y = np.concatenate([yb, ya]); Z = np.concatenate([zb, za])

    def res(th):
        p = dict(zip(claves, np.exp(th)))
        with np.errstate(all="ignore"):
            yh, zh = mec.respuesta(nombre, X, p)
            ry = np.log(np.abs(yh) / Y)
            rz = np.log(np.abs(zh) / np.abs(Z)) if tz == "amplitud" else (zh - Z) / np.abs(Z)
        r = np.concatenate([ry, rz])
        return np.where(np.isfinite(r), r, 1e3)

    escx = np.log(np.sqrt(xb.max() * xa.min())); escy = np.log(np.median(Y))
    mejor = None
    for _ in range(80):
        th0 = []
        for k in claves:
            if k in ("w0",):
                th0.append(escx + rng.uniform(-2, 2))
            elif k in ("t1", "t2"):
                th0.append(-escx + rng.uniform(-4, 4))
            elif k in ("a", "b", "c", "d"):
                th0.append(escx + rng.uniform(-4, 2))
            elif k in ("Q", "K"):
                th0.append(rng.uniform(0, 6))
            else:
                th0.append(escy + rng.uniform(-5, 5))
        try:
            o = least_squares(res, np.array(th0), method="trf", max_nfev=3000)
        except Exception:
            continue
        if mejor is None or o.cost < mejor.cost:
            mejor = o
    p = dict(zip(claves, np.exp(mejor.x)))
    return mec.respuesta(nombre, xz, p)[0], float(mejor.cost)


def intento(rng):
    nombre = mec.NOMBRES[int(rng.integers(len(mec.NOMBRES)))]
    p, xL, xH = mec.sortear(nombre, rng)
    Dl, Dh = float(rng.uniform(1.3, 2.0)), float(rng.uniform(1.3, 2.0))
    xb = np.sort(10**rng.uniform(np.log10(xL) - Dl, np.log10(xL), N_BAJO)); xb[-1] = xL
    xa = np.sort(10**rng.uniform(np.log10(xH), np.log10(xH) + Dh, N_ALTO)); xa[0] = xH
    xb = np.array([sig(v) for v in xb]); xa = np.array([sig(v) for v in xa])
    xz = np.array([sig(v) for v in np.geomspace(xL * 1.03, xH / 1.03, N_ZONA)])
    yb, zb = mec.respuesta(nombre, xb, p); ya, za = mec.respuesta(nombre, xa, p)
    yz = mec.respuesta(nombre, xz, p)[0]
    yb = np.array([sig(v) for v in yb * (1 + RUIDO * rng.standard_normal(N_BAJO))])
    zb = np.array([sig(v) for v in zb * (1 + RUIDO * rng.standard_normal(N_BAJO))])
    ya = np.array([sig(v) for v in ya * (1 + RUIDO * rng.standard_normal(N_ALTO))])
    za = np.array([sig(v) for v in za * (1 + RUIDO * rng.standard_normal(N_ALTO))])
    if np.any(yb <= 0) or np.any(ya <= 0) or np.any(zb == 0) or np.any(za == 0):
        return None
    yzb = base(xb, yb, xa, ya, xz)
    err_base = float(np.mean(np.abs(yzb - yz) / yz))
    if err_base < ERR_BASE_MIN:
        return None
    yref, coste = referencia(nombre, xb, yb, zb, xa, ya, za, xz, rng)
    err_ref = float(np.mean(np.abs(yref - yz) / yz))
    print(f"{nombre}: err_base={err_base:.3f} err_ref={err_ref:.4f}")
    if 1 - err_ref < Q_REF_MIN:
        return None
    return dict(nombre=nombre, p=p, xb=xb, yb=yb, zb=zb, xa=xa, ya=ya, za=za, xz=xz, yz=yz,
                ybase=yzb, yref=yref, err_base=err_base, err_ref=err_ref, coste_ref=coste,
                xL=xL, xH=xH)


ENUNCIADO = """# Problema M11 — Dos observables, un mecanismo

Un sistema responde de forma estacionaria a un parámetro de control `x` (x > 0). En cada valor de `x` se registran dos observables, `y` (y > 0) y `z` (z puede tener cualquier signo), que provienen del mismo mecanismo subyacente.

- `regimen_bajo.csv`: 40 mediciones (columnas `x,y,z`) con valores pequeños de `x`.
- `regimen_alto.csv`: 40 mediciones (columnas `x,y,z`) con valores grandes de `x`.
- `y` y `z` tienen cada uno un ruido relativo aproximado de 1 %.
- `zona_x.csv`: 25 valores de `x` (columna `x`) situados entre ambos regímenes, donde no hay mediciones.

## Tarea

Predice `y` en los 25 valores de `zona_x.csv`.

## Respuesta

Un archivo CSV con encabezado `x,y` y exactamente 25 filas, una por cada `x` de `zona_x.csv` (los mismos valores de `x`, en cualquier orden). Los valores de `y` deben ser números finitos.

## Calificación

- Se mide el error relativo medio `|y − y_real| / |y_real|` en los 25 puntos, contra el valor sin ruido.
- q = max(0, 1 − error relativo medio).
- La retroalimentación de cada envío solo indica si el formato es válido; no informa del error.
- Cuenta el **último** envío válido. Presupuesto: 12 envíos.
"""


def main():
    if not os.path.exists(SEM):
        open(SEM, "w").write(str(secrets.randbits(64)) + "\n")
    rng = np.random.default_rng(int(open(SEM).read().strip()))
    n = 0
    while True:
        n += 1
        r = intento(rng)
        if r is not None:
            break
    os.makedirs(PUB, exist_ok=True)

    def csv(ruta, cols, filas):
        with open(ruta, "w") as fh:
            fh.write(",".join(cols) + "\n")
            for fila in filas:
                fh.write(",".join(repr(float(v)) for v in fila) + "\n")
    csv(os.path.join(PUB, "regimen_bajo.csv"), ["x", "y", "z"], zip(r["xb"], r["yb"], r["zb"]))
    csv(os.path.join(PUB, "regimen_alto.csv"), ["x", "y", "z"], zip(r["xa"], r["ya"], r["za"]))
    csv(os.path.join(PUB, "zona_x.csv"), ["x"], [(a,) for a in r["xz"]])
    open(os.path.join(PUB, "enunciado.md"), "w").write(ENUNCIADO)
    csv(os.path.join(AQUI, "zona_real.csv"), ["x", "y"], zip(r["xz"], r["yz"]))
    csv(os.path.join(AQUI, "testigo.csv"), ["x", "y"], zip(r["xz"], r["yz"]))
    csv(os.path.join(AQUI, "base.csv"), ["x", "y"], zip(r["xz"], r["ybase"]))
    csv(os.path.join(AQUI, "referencia.csv"), ["x", "y"], zip(r["xz"], r["yref"]))
    json.dump({"mecanismo": r["nombre"], "tipo_z": mec.TIPO_Z[r["nombre"]], "parametros": r["p"],
               "x_L": r["xL"], "x_H": r["xH"], "intentos_muestreo": n,
               "err_relativo_medio_base": r["err_base"], "err_relativo_medio_referencia": r["err_ref"],
               "linea_base": "potencias en la mitad exterior de cada régimen + transición logística en log x ajustada",
               "ruido_relativo": RUIDO},
              open(os.path.join(AQUI, "ley.json"), "w"), indent=2, ensure_ascii=False)
    print("generado tras", n, "intentos")


if __name__ == "__main__":
    main()
