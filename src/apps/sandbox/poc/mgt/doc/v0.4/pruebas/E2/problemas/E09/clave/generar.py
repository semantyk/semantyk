"""Generador del problema E09. Todo sale de semilla.txt (si no existe, se crea una vez con `secrets`).
Escribe la mitad pública en PROY (meta.json, publico/) y la clave en esta carpeta.

Mecanismo oculto (inhibición por exceso de sustrato, cooperativa y no competitiva):
    y(x) = V·x / (K + x) / (1 + (x/Ki)^n),   n ∈ [1,45; 1,80],  Ki/K ∈ [1; 6,3].
Régimen bajo: y ≈ (V/K)·x. Régimen alto: y ≈ V·Ki^n / x^n (pendiente −n en log-log, no −1).
Datos: x ∈ xp·d1·[0,02; 0,15] (12 puntos) y x ∈ xp·d2·[6; 40] (12 puntos), con xp la posición del
máximo y d1, d2 ∈ [0,8; 1,25] al azar; ruido relativo 1,5 %. Zona oculta: 15 puntos geométricos en
xp·d·[0,25; 4], d ∈ [0,7; 1,4], para que el centro de la zona no delate el máximo.
"""
import os, json, secrets
import numpy as np
from scipy.optimize import minimize_scalar

AQUI = os.path.dirname(os.path.abspath(__file__))
ID = "E09"
PROY = f"/mnt/project-files/mgt/pruebas/E2/problemas/{ID}"
PUB = os.path.join(PROY, "publico")
RUIDO = 0.015


def leer_semilla():
    p = os.path.join(AQUI, "semilla.txt")
    if not os.path.exists(p):
        open(p, "w").write(str(secrets.randbits(63)))
    return int(open(p).read().strip())


def y_mec(x, V, K, Ki, n):
    x = np.asarray(x, dtype=float)
    return V * x / (K + x) / (1 + (x / Ki) ** n)


def g6(v):
    return np.array([float(f"{t:.6g}") for t in np.atleast_1d(v)])


def construir(semilla):
    rng = np.random.default_rng(semilla)
    V = 10 ** rng.uniform(0, 1.5)
    K = 10 ** rng.uniform(-1, 1)
    Ki = K * 10 ** rng.uniform(0, 0.8)
    n = rng.uniform(1.45, 1.80)
    xp = float(np.exp(minimize_scalar(lambda u: -y_mec(np.exp(u), V, K, Ki, n),
                                      bounds=(np.log(K) - 6, np.log(Ki) + 6), method="bounded").x))
    d1, d2, d = rng.uniform(0.8, 1.25), rng.uniform(0.8, 1.25), rng.uniform(0.7, 1.4)
    xb = g6(xp * d1 * np.geomspace(0.02, 0.15, 12))
    xa = g6(xp * d2 * np.geomspace(6, 40, 12))
    xz = g6(xp * d * np.geomspace(0.25, 4, 15))
    yb = y_mec(xb, V, K, Ki, n) * (1 + RUIDO * rng.standard_normal(len(xb)))
    ya = y_mec(xa, V, K, Ki, n) * (1 + RUIDO * rng.standard_normal(len(xa)))
    real = y_mec(xz, V, K, Ki, n)
    par = {"V": V, "K": K, "Ki": Ki, "n": n, "x_max": xp, "y_max": float(y_mec(xp, V, K, Ki, n)),
           "d_bajo": d1, "d_alto": d2, "d_zona": d, "ruido": RUIDO}
    return {"pub": {"bajo": (xb, yb), "alto": (xa, ya), "zona": xz}, "real": real, "par": par}


ENUNCIADO = r"""# Problema E09 — Un máximo que nadie midió

Una magnitud `y(x) > 0` (una velocidad de transformación) depende de una concentración `x > 0`. Se midió en dos regímenes:

- `bajo.csv`: 12 mediciones a concentraciones bajas (columnas `x,y`);
- `alto.csv`: 12 mediciones a concentraciones altas (columnas `x,y`).

En el régimen bajo `y` crece con `x`; en el alto, decrece. Entre ambos hay un máximo que no se midió. No se sabe nada más del sistema: ni cuántos procesos intervienen ni de qué forma.

- `zona_x.csv`: 15 concentraciones intermedias (columna `x`), sin mediciones.

Todas las mediciones tienen un error aleatorio relativo independiente de aproximadamente 1,5 % (desviación estándar). No hay errores sistemáticos.

## Tarea

Predice `y(x)` en las 15 concentraciones de `zona_x.csv`, con su incertidumbre.

## Respuesta

Un archivo JSON con tres claves:

- `"y"`: objeto con exactamente 15 claves, los valores de `zona_x.csv` escritos como texto tal como aparecen en el archivo, y como valores números finitos.
- `"sd"`: objeto con las mismas 15 claves; cada valor es la desviación estándar (> 0) que atribuyes a tu predicción.
- `"nota"`: texto no vacío de hasta 600 caracteres: qué forma usaste y en qué te apoyaste. No se califica.

Ejemplo de forma (valores inventados): `{"y": {"@X0@": 1.0, …}, "sd": {"@X0@": 0.1, …}, "nota": "…"}`

## Calificación

- `ē` = error relativo medio `|y_pred − y_real| / y_real` en los 15 puntos, contra el valor verdadero del sistema (sin ruido).
- `q = exp(−ē / 0,20)`. Se informa aparte el CRPS gaussiano de tus `sd` (no entra en `q`).
- Envía con `e2-enviar <archivo>`. Tienes **8 envíos**; cuenta el **último** válido. La retroalimentación solo dice si el formato es válido.
"""


def escribir(inst, semilla):
    os.makedirs(PUB, exist_ok=True)
    p = inst["pub"]
    for nombre, (x, y) in (("bajo.csv", p["bajo"]), ("alto.csv", p["alto"])):
        with open(os.path.join(PUB, nombre), "w") as fh:
            fh.write("x,y\n" + "".join(f"{a:.6g},{b:.6g}\n" for a, b in zip(x, y)))
    with open(os.path.join(PUB, "zona_x.csv"), "w") as fh:
        fh.write("x\n" + "".join(f"{a:.6g}\n" for a in p["zona"]))
    open(os.path.join(PUB, "enunciado.md"), "w").write(ENUNCIADO.replace("@X0@", f"{p['zona'][0]:.6g}"))
    json.dump({"id": ID, "familia": "velocidad con máximo entre dos regímenes", "clase": "reconciliacion",
               "adversarial": False, "tipo": "oculto", "presupuesto": 8, "seleccion": "ultima"},
              open(os.path.join(PROY, "meta.json"), "w"), ensure_ascii=False, indent=1)
    with open(os.path.join(AQUI, "zona_real.csv"), "w") as fh:
        fh.write("x,y\n" + "".join(f"{a:.6g},{b:.10g}\n" for a, b in zip(p["zona"], inst["real"])))
    json.dump({"y": {f"{a:.6g}": float(f"{b:.10g}") for a, b in zip(p["zona"], inst["real"])},
               "sd": {f"{a:.6g}": float(f"{0.002 * b:.6g}") for a, b in zip(p["zona"], inst["real"])},
               "nota": "testigo: mecanismo verdadero (saturación por x/(K+x) e inhibición 1/(1+(x/Ki)^n)) con parámetros ocultos."},
              open(os.path.join(AQUI, "testigo.json"), "w"), ensure_ascii=False, indent=1)
    json.dump({**inst["par"], "semilla": semilla}, open(os.path.join(AQUI, "parametros.json"), "w"), indent=1)


def main():
    s = leer_semilla()
    escribir(construir(s), s)


if __name__ == "__main__":
    main()
