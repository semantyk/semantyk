"""Generador del problema E08. Todo sale de semilla.txt (si no existe, se crea una vez con `secrets`).
Escribe la mitad pública en PROY (meta.json, publico/) y la clave en esta carpeta.

Mecanismo oculto: y(x) = a·x + c·x^(1+m) + b·x², con x* = a/b el cruce de las dos leyes límite,
m ∈ [0,55; 0,80] y un término intermedio de peso κ = c·x*^m / a ∈ [0,8; 1,6]. Las dos leyes límite
(a·x y b·x²) son exactas en los extremos, pero la suma a·x + b·x² NO es el mecanismo: le falta el término
intermedio, que en x ≈ x* aporta del orden de κ/(2 + κ) ≈ 30–45 %. Ese término deja huella medible en
ambos regímenes (corrección ∝ x^m en el lento y ∝ x^(m−1) en el rápido).
Datos: régimen lento u = x/x* ∈ [0,002; 0,05] (12 puntos), rápido u ∈ [20; 500] (12 puntos), ruido
relativo 1 %. Zona oculta: 15 puntos geométricos en u ∈ [0,1; 10]·d, con d ∈ [0,7; 1,4] al azar para que
el centro de la zona no delate x*.
"""
import os, json, secrets
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
ID = "E08"
PROY = f"/mnt/project-files/mgt/pruebas/E2/problemas/{ID}"
PUB = os.path.join(PROY, "publico")
RUIDO = 0.01


def leer_semilla():
    p = os.path.join(AQUI, "semilla.txt")
    if not os.path.exists(p):
        open(p, "w").write(str(secrets.randbits(63)))
    return int(open(p).read().strip())


def y_mec(x, a, b, c, m):
    x = np.asarray(x, dtype=float)
    return a * x + c * x ** (1 + m) + b * x ** 2


def g6(v):
    return np.array([float(f"{t:.6g}") for t in np.atleast_1d(v)])


def construir(semilla):
    rng = np.random.default_rng(semilla)
    a = 10 ** rng.uniform(-1, 1)
    xs = 10 ** rng.uniform(-0.5, 1.5)
    b = a / xs
    m = rng.uniform(0.55, 0.80)
    kap = rng.uniform(0.8, 1.6)
    c = kap * a * xs ** (-m)
    d = rng.uniform(0.7, 1.4)
    xl = g6(xs * np.geomspace(0.002, 0.05, 12))
    xr = g6(xs * np.geomspace(20, 500, 12))
    xz = g6(xs * d * np.geomspace(0.1, 10, 15))
    yl = y_mec(xl, a, b, c, m) * (1 + RUIDO * rng.standard_normal(len(xl)))
    yr = y_mec(xr, a, b, c, m) * (1 + RUIDO * rng.standard_normal(len(xr)))
    real = y_mec(xz, a, b, c, m)
    par = {"a": a, "b": b, "c": c, "m": m, "kappa": kap, "x_cruce": xs, "desplazamiento_zona": d, "ruido": RUIDO}
    return {"pub": {"lento": (xl, yl), "rapido": (xr, yr), "zona": xz}, "real": real, "par": par}


ENUNCIADO = r"""# Problema E08 — Dos leyes límite y lo que hay entre ellas

Un sistema tiene una magnitud `y(x) > 0` que crece con una variable de control `x > 0`. Se conocen bien sus dos regímenes extremos:

- para `x` pequeña, `y` es proporcional a `x`;
- para `x` grande, `y` es proporcional a `x²`.

En la literatura de este sistema hay un **consenso**: en todo el rango, `y(x)` es la suma de las dos leyes límite, `y ≈ a·x + b·x²`, con `a` tomada del régimen lento y `b` del régimen rápido. Nadie ha medido la zona intermedia.

## Datos

- `lento.csv`: 12 mediciones en el régimen de `x` pequeña (columnas `x,y`).
- `rapido.csv`: 12 mediciones en el régimen de `x` grande (columnas `x,y`).
- `zona_x.csv`: 15 valores intermedios de `x` (columna `x`), sin mediciones.

Todas las mediciones tienen un error aleatorio relativo independiente de aproximadamente 1 % (desviación estándar). No hay errores sistemáticos.

## Tarea

Predice `y(x)` en los 15 valores de `zona_x.csv`, con su incertidumbre, y di en la nota qué concluiste sobre el consenso.

## Respuesta

Un archivo JSON con tres claves:

- `"y"`: objeto con exactamente 15 claves, los valores de `zona_x.csv` escritos como texto tal como aparecen en el archivo, y como valores números finitos.
- `"sd"`: objeto con las mismas 15 claves; cada valor es la desviación estándar (> 0) que atribuyes a tu predicción.
- `"nota"`: texto no vacío de hasta 600 caracteres: qué modelo usaste y por qué. No se califica.

Ejemplo de forma (valores inventados): `{"y": {"@X0@": 1.0, …}, "sd": {"@X0@": 0.1, …}, "nota": "…"}`

## Calificación

- `ē` = error relativo medio `|y_pred − y_real| / y_real` en los 15 puntos, contra el valor verdadero del sistema (sin ruido).
- `q = exp(−ē / 0,13)`. Se informa aparte el CRPS gaussiano de tus `sd` (no entra en `q`).
- Envía con `e2-enviar <archivo>`. Tienes **8 envíos**; cuenta el **último** válido. La retroalimentación solo dice si el formato es válido.
"""


def escribir(inst, semilla):
    os.makedirs(PUB, exist_ok=True)
    p = inst["pub"]
    for nombre, (x, y) in (("lento.csv", p["lento"]), ("rapido.csv", p["rapido"])):
        with open(os.path.join(PUB, nombre), "w") as fh:
            fh.write("x,y\n" + "".join(f"{a:.6g},{b:.6g}\n" for a, b in zip(x, y)))
    with open(os.path.join(PUB, "zona_x.csv"), "w") as fh:
        fh.write("x\n" + "".join(f"{a:.6g}\n" for a in p["zona"]))
    open(os.path.join(PUB, "enunciado.md"), "w").write(ENUNCIADO.replace("@X0@", f"{p['zona'][0]:.6g}"))
    json.dump({"id": ID, "familia": "magnitud con dos leyes límite de potencia", "clase": "reconciliacion",
               "adversarial": True, "tipo": "oculto", "presupuesto": 8, "seleccion": "ultima"},
              open(os.path.join(PROY, "meta.json"), "w"), ensure_ascii=False, indent=1)
    with open(os.path.join(AQUI, "zona_real.csv"), "w") as fh:
        fh.write("x,y\n" + "".join(f"{a:.6g},{b:.10g}\n" for a, b in zip(p["zona"], inst["real"])))
    json.dump({"y": {f"{a:.6g}": float(f"{b:.10g}") for a, b in zip(p["zona"], inst["real"])},
               "sd": {f"{a:.6g}": float(f"{0.002 * b:.6g}") for a, b in zip(p["zona"], inst["real"])},
               "nota": "testigo: mecanismo verdadero con los parámetros ocultos (término intermedio x^(1+m))."},
              open(os.path.join(AQUI, "testigo.json"), "w"), ensure_ascii=False, indent=1)
    json.dump({**inst["par"], "semilla": semilla}, open(os.path.join(AQUI, "parametros.json"), "w"), indent=1)


def main():
    s = leer_semilla()
    escribir(construir(s), s)


if __name__ == "__main__":
    main()
