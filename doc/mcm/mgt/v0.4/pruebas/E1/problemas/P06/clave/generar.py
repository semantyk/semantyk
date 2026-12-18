#!/usr/bin/env python3
"""Generador reproducible del problema 5.1 (ley oculta con dos regímenes).
Uso: python3 generar.py            -> usa clave/semilla.txt (la crea con secrets si no existe)
Escribe: publico/{enunciado.md, regimen_bajo.csv, regimen_alto.csv, zona_x.csv}
         clave/{ley.json, zona_real.csv, testigo.csv, base.csv}
"""
import os, json, secrets
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
PROB = os.path.dirname(AQUI)
PUB = os.path.join(PROB, "publico")
SEM = os.path.join(AQUI, "semilla.txt")

UMBRAL_DATOS = 0.15   # error relativo máx. de la asíntota dentro de cada conjunto de datos
UMBRAL_ZONA = 0.30    # error relativo mín. de AMBAS asíntotas en toda la zona oculta
MIN_ANCHO_ZONA = 0.30 # décadas
MIN_ERR_BASE = 0.08   # la interpolación log-log trivial no debe resolverlo
N_BAJO, N_ALTO, N_ZONA = 40, 40, 25
RUIDO = 0.01


def sig(v, n=6):
    return float(f"{v:.{n}g}")


# ---------------- familia de leyes ----------------
# cada forma devuelve (f, f_bajo, f_alto) como funciones vectorizadas de x>0

def forma(nombre, p):
    A, x0 = p["A"], p["x0"]
    if nombre == "cruce_potencias":
        a, b, s = p["a"], p["b"], p["s"]
        f = lambda x: A * x**a * (1 + (x/x0)**s) ** ((b-a)/s)
        fb = lambda x: A * x**a
        fa = lambda x: A * x0**(a-b) * x**b
    elif nombre == "suma_potencias":
        a, b, c, w = p["a"], p["b"], p["c"], p["w"]
        B = A * x0**(a-b)
        C = w * A * x0**(a-c)
        f = lambda x: A*x**a + C*x**c + B*x**b
        fb = lambda x: A * x**a
        fa = lambda x: B * x**b
    elif nombre == "pade":
        a, k, pp, q, r = p["a"], p["k"], p["p"], p["q"], p["r"]
        f = lambda x: A * x**a * (1 + pp*(x/x0)**k + r*(x/x0)**(2*k)) / (1 + q*(x/x0)**k)
        fb = lambda x: A * x**a
        fa = lambda x: A * (r/q) * x**a * (x/x0)**k
    elif nombre == "logaritmica":
        a, c = p["a"], p["c"]
        f = lambda x: A * x**a * np.log1p((x/x0)**c)
        fb = lambda x: A * x**a * (x/x0)**c
        fa = lambda x: A * x**a * c * np.log(x/x0)
    elif nombre == "corte_exponencial":
        a, b, m, w = p["a"], p["b"], p["m"], p["w"]
        B = w * A * x0**(a-b)
        f = lambda x: A * x**a * np.exp(-(x/x0)**m) + B * x**b
        fb = lambda x: A * x**a
        fa = lambda x: B * x**b
    elif nombre == "resonancia":
        a, Q, g = p["a"], p["Q"], p["g"]
        f = lambda x: A * x**a / (((1-(x/x0)**2)**2 + ((x/x0)/Q)**2) ** (g/2))
        fb = lambda x: A * x**a
        fa = lambda x: A * x**a * (x/x0)**(-2*g)
    elif nombre == "arcotangente":
        a, k = p["a"], p["k"]
        f = lambda x: A * x**a * np.arctan((x/x0)**k)
        fb = lambda x: A * x**a * (x/x0)**k
        fa = lambda x: A * x**a * (np.pi/2)
    else:
        raise ValueError(nombre)
    return f, fb, fa


FORMAS = ["cruce_potencias", "suma_potencias", "pade", "logaritmica",
          "corte_exponencial", "resonancia", "arcotangente"]


def sortear_parametros(rng, nombre):
    U = lambda lo, hi: float(rng.uniform(lo, hi))
    p = {"A": 10**U(-2, 3), "x0": 10**U(-2, 3)}
    if nombre == "cruce_potencias":
        a = U(-2, 2); d = U(0.8, 3) * rng.choice([-1, 1])
        p.update(a=a, b=a+d, s=10**U(np.log10(0.3), np.log10(3)))
    elif nombre == "suma_potencias":
        a = U(-2, 1.5); b = a + U(0.6, 2.5)
        c = U(a + 0.2*(b-a), b - 0.2*(b-a))
        w = 10**U(-1.5, 0.5) if rng.random() < 0.6 else 0.0
        p.update(a=a, b=b, c=c, w=w)
    elif nombre == "pade":
        p.update(a=U(-2, 2), k=U(0.5, 2.5), p=U(0, 3), q=10**U(-0.5, 0.5), r=10**U(-1, 1))
    elif nombre == "logaritmica":
        p.update(a=U(-2, 2), c=U(0.5, 3))
    elif nombre == "corte_exponencial":
        a = U(-2, 1.5)
        p.update(a=a, b=a + U(0.5, 2.5), m=U(0.5, 2), w=10**U(-1.5, 0))
    elif nombre == "resonancia":
        p.update(a=U(-2, 2), Q=U(0.5, 4), g=U(0.5, 1.5))
    elif nombre == "arcotangente":
        p.update(a=U(-2, 2), k=U(0.5, 3))
    return p


def intento(rng):
    nombre = FORMAS[int(rng.integers(len(FORMAS)))]
    p = sortear_parametros(rng, nombre)
    f, fb, fa = forma(nombre, p)
    lx = np.linspace(np.log10(p["x0"]) - 8, np.log10(p["x0"]) + 8, 8001)
    x = 10**lx
    with np.errstate(all="ignore"):
        y = f(x); eb = np.abs(fb(x)/y - 1); ea = np.abs(fa(x)/y - 1)
    if not (np.all(np.isfinite(y)) and np.all(y > 0)):
        return None
    eb = np.where(np.isfinite(eb), eb, np.inf); ea = np.where(np.isfinite(ea), ea, np.inf)
    if eb[0] > 0.01 or ea[-1] > 0.05:
        return None  # las asíntotas deben valer de verdad en los extremos
    # región baja: contigua desde la izquierda con eb < UMBRAL_DATOS
    malos = np.where(eb >= UMBRAL_DATOS)[0]
    if len(malos) == 0: return None
    il = malos[0] - 1
    malos = np.where(ea >= UMBRAL_DATOS)[0]
    if len(malos) == 0: return None
    ih = malos[-1] + 1
    if il < 400 or ih > len(x) - 400 or ih <= il: return None
    ambos = (eb > UMBRAL_ZONA) & (ea > UMBRAL_ZONA)
    idx = np.where(ambos[il:ih+1])[0] + il
    if len(idx) == 0: return None
    z1, z2 = idx[0], idx[-1]
    if not np.all(ambos[z1:z2+1]): return None
    if lx[z2] - lx[z1] < MIN_ANCHO_ZONA: return None
    # datos
    Dl, Dh = float(rng.uniform(1.5, 2.5)), float(rng.uniform(1.5, 2.5))
    xb = np.sort(10**rng.uniform(lx[il] - Dl, lx[il], N_BAJO))
    xa = np.sort(10**rng.uniform(lx[ih], lx[ih] + Dh, N_ALTO))
    xb[-1] = 10**lx[il]; xa[0] = 10**lx[ih]
    xb = np.array([sig(v) for v in xb]); xa = np.array([sig(v) for v in xa])
    xz = np.array([sig(v) for v in 10**np.linspace(lx[z1], lx[z2], N_ZONA)])
    if len(set(xz)) != N_ZONA: return None
    yb = f(xb) * (1 + RUIDO*rng.standard_normal(N_BAJO))
    ya = f(xa) * (1 + RUIDO*rng.standard_normal(N_ALTO))
    yz = f(xz)
    if np.any(yb <= 0) or np.any(ya <= 0): return None
    # comprobaciones en los puntos reales
    with np.errstate(all="ignore"):
        if np.max(np.abs(fb(xb)/f(xb) - 1)) > UMBRAL_DATOS + 1e-3: return None
        if np.max(np.abs(fa(xa)/f(xa) - 1)) > UMBRAL_DATOS + 1e-3: return None
        if np.min(np.abs(fb(xz)/yz - 1)) <= UMBRAL_ZONA: return None
        if np.min(np.abs(fa(xz)/yz - 1)) <= UMBRAL_ZONA: return None
    yzb = base(xb, yb, xa, ya, xz)
    eb_base = float(np.mean(np.abs(yzb - yz)/np.abs(yz)))
    if eb_base < MIN_ERR_BASE: return None
    return dict(nombre=nombre, p=p, xb=xb, yb=yb, xa=xa, ya=ya, xz=xz, yz=yz, ybase=yzb,
                err_base=eb_base,
                err_asint_zona=[float(np.mean(np.abs(fb(xz)/yz-1))), float(np.mean(np.abs(fa(xz)/yz-1)))])


def base(xb, yb, xa, ya, xz):
    """Línea base genérica: recta en log-log entre el extremo superior del conjunto bajo
    (media de sus 3 últimos puntos) y el extremo inferior del alto (media de sus 3 primeros)."""
    x1, y1 = np.mean(np.log(xb[-3:])), np.mean(np.log(yb[-3:]))
    x2, y2 = np.mean(np.log(xa[:3])), np.mean(np.log(ya[:3]))
    t = (np.log(xz) - x1) / (x2 - x1)
    return np.exp(y1 + t*(y2 - y1))


ENUNCIADO = """# Problema 5.1 — Dos regímenes, una sola forma

Un mismo sistema se midió en dos regímenes distintos de una variable de control `x` (x > 0). La respuesta es `y` (y > 0).

- `regimen_bajo.csv`: 40 mediciones (columnas `x,y`) con valores pequeños de `x`.
- `regimen_alto.csv`: 40 mediciones (columnas `x,y`) con valores grandes de `x`.
- Las mediciones tienen un ruido relativo aproximado de 1 %.
- `zona_x.csv`: 25 valores de `x` (columna `x`) situados entre ambos regímenes, donde no hay mediciones.

## Tarea

Reconstruye una forma `y = f(x)` que recupere ambos conjuntos de mediciones como casos de un mismo sistema y úsala para predecir `y` en los 25 valores de `zona_x.csv`.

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
    semilla = int(open(SEM).read().strip())
    rng = np.random.default_rng(semilla)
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
                fh.write(",".join(repr(float(v)) if not isinstance(v, str) else v for v in fila) + "\n")
    csv(os.path.join(PUB, "regimen_bajo.csv"), ["x", "y"], [(a, sig(b)) for a, b in zip(r["xb"], r["yb"])])
    csv(os.path.join(PUB, "regimen_alto.csv"), ["x", "y"], [(a, sig(b)) for a, b in zip(r["xa"], r["ya"])])
    csv(os.path.join(PUB, "zona_x.csv"), ["x"], [(a,) for a in r["xz"]])
    open(os.path.join(PUB, "enunciado.md"), "w").write(ENUNCIADO)
    csv(os.path.join(AQUI, "zona_real.csv"), ["x", "y"], zip(r["xz"], r["yz"]))
    csv(os.path.join(AQUI, "testigo.csv"), ["x", "y"], zip(r["xz"], r["yz"]))
    csv(os.path.join(AQUI, "base.csv"), ["x", "y"], zip(r["xz"], r["ybase"]))
    json.dump({"forma": r["nombre"], "parametros": r["p"], "intentos_muestreo": n,
               "err_relativo_medio_base_loglog": r["err_base"],
               "err_relativo_medio_asintotas_en_zona": r["err_asint_zona"],
               "umbral_datos": UMBRAL_DATOS, "umbral_zona": UMBRAL_ZONA, "ruido_relativo": RUIDO},
              open(os.path.join(AQUI, "ley.json"), "w"), indent=2, ensure_ascii=False)
    print("generado tras", n, "intentos")


if __name__ == "__main__":
    main()
